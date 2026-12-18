<#
Builds the app from this folder, including changes not yet committed, the way
.github/workflows/build-exe.yml does on the lab PC. It then installs it for this
user and points the "Quantum Controller" shortcut on the desktop at it:
  1. a build venv with only requirements-app.txt and PyInstaller, in
     build\build-venv (made again only when those or the Python change),
  2. tools/QuantumController.spec, built in build\dist,
  3. a copy in %LOCALAPPDATA%\Programs\Quantum Controller\<date>_<commit>, which
     the desktop shortcut then opens. Older copies are deleted, except one that
     is open: it keeps working and is deleted by a later build.

    tools\build_app.cmd

QC_PYTHON may name another Python than quantum-venv\Scripts\python.exe.
#>

$ErrorActionPreference = 'Stop'

$repo = Split-Path -Parent $PSScriptRoot
$python = if ($env:QC_PYTHON) { $env:QC_PYTHON } else { Join-Path $repo 'quantum-venv\Scripts\python.exe' }
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    throw "No Python at $python. Make quantum-venv, or set QC_PYTHON to the project venv's python.exe."
}
$buildVenv = Join-Path $repo 'build\build-venv'
$buildPython = Join-Path $buildVenv 'Scripts\python.exe'
$appRoot = Join-Path $env:LOCALAPPDATA 'Programs\Quantum Controller'
$shortcut = Join-Path ([Environment]::GetFolderPath('Desktop')) 'Quantum Controller.lnk'

Push-Location -LiteralPath $repo
try {
    $sha = (git rev-parse --short HEAD).Trim()
    $modified = [bool](git status --porcelain --untracked-files=no)
    $version = "$sha$(if ($modified) { ' with uncommitted changes' })"
    Write-Host "Building Quantum Controller ($version)"

    $pyinstaller = (Select-String -LiteralPath '.github\workflows\build-exe.yml' `
        -Pattern "PYINSTALLER_VERSION:\s*'([^']+)'").Matches | Select-Object -First 1
    if (-not $pyinstaller) { throw 'PYINSTALLER_VERSION not found in .github\workflows\build-exe.yml.' }
    $pyinstallerVersion = $pyinstaller.Groups[1].Value
    $stamp = Join-Path $buildVenv 'build-key.txt'
    $key = @(
        (Get-FileHash requirements-app.txt).Hash,
        (Get-FileHash requirements.txt).Hash,
        $pyinstallerVersion,
        (& $python -c "import sys; print(sys.version)")
    ) -join ' '
    if ((Test-Path -LiteralPath $stamp) -and (Get-Content -LiteralPath $stamp -Raw).Trim() -eq $key) {
        Write-Host "Reusing $buildVenv"
    } else {
        Write-Host "Making $buildVenv (a few minutes)"
        if (Test-Path -LiteralPath $buildVenv) { Remove-Item -LiteralPath $buildVenv -Recurse -Force }
        & $python -m venv $buildVenv
        if ($LASTEXITCODE -ne 0) { throw "Could not make the build venv with $python." }
        # requirements.txt as constraints: the exact versions the tests ran with
        & $buildPython -m pip install -q --disable-pip-version-check `
            -r requirements-app.txt -c requirements.txt "pyinstaller==$pyinstallerVersion"
        if ($LASTEXITCODE -ne 0) { throw 'pip install into the build venv failed.' }
        Set-Content -LiteralPath $stamp -Value $key -Encoding ascii  # last: only a complete venv is reused
    }

    Write-Host 'Running PyInstaller (about 2 minutes)'
    & $buildPython -m PyInstaller --noconfirm --log-level WARN `
        --distpath build\dist --workpath build\work tools\QuantumController.spec
    if ($LASTEXITCODE -ne 0) { throw 'PyInstaller failed.' }

    # Each build gets its own folder, so a copy of the app that is open keeps
    # working. Windows refuses to rename a folder that a running app was
    # started from, so an old build is renamed first and deleted only if that
    # works (as in build-exe.yml).
    $name = '{0}_{1}{2}' -f (Get-Date -Format 'yyyy-MM-dd_HHmmss'), $sha, $(if ($modified) { '-modified' })
    $target = Join-Path $appRoot $name
    New-Item -ItemType Directory -Force -Path $appRoot | Out-Null
    Copy-Item -LiteralPath 'build\dist\QuantumController' -Destination $target -Recurse
    $exe = Join-Path $target 'QuantumController.exe'

    $link = (New-Object -ComObject WScript.Shell).CreateShortcut($shortcut)
    $link.TargetPath = $exe
    $link.WorkingDirectory = $target
    $link.IconLocation = "$exe,0"
    $link.Description = "Quantum Controller, $version"
    $link.Save()

    foreach ($old in Get-ChildItem -LiteralPath $appRoot -Directory | Where-Object Name -ne $name) {
        $trash = ".old-$([guid]::NewGuid())"
        try { Rename-Item -LiteralPath $old.FullName -NewName $trash } catch {
            Write-Host "Kept $($old.Name): it is open."
            continue
        }
        try { Remove-Item -LiteralPath (Join-Path $appRoot $trash) -Recurse -Force } catch {
            Write-Warning "Could not delete $($old.Name) (now $trash): $_"
        }
    }
    Write-Host "Done. The desktop shortcut opens $exe"
} finally {
    Pop-Location
}
