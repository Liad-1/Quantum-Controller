<#
Runs the software tests on what is pushed, before it leaves this PC. The git
pre-push hook runs it for every `git push`, from a terminal or from VS Code.
For each commit being pushed it checks that commit out into a temporary
worktree, so it tests exactly what is pushed: not uncommitted changes, and
without untracked files. There it runs pytest without --hardware, with
quantum-venv. If a test fails, git pushes nothing.

A commit that passed is not tested again (e.g. pushing a branch, then the same
commit to to-master/*): passed commits are listed in .git\pre-push-passed.txt.
The lab PC still runs the hardware tests before master moves (tests.yml).
To build the app and update the desktop shortcut, run tools\build_app.cmd.

Install the hook once per clone (writes .git/hooks/pre-push):
    powershell -ExecutionPolicy Bypass -File tools\pre_push.ps1 -Install
Skip the tests for one push:
    git push --no-verify
QC_PYTHON may name another Python than quantum-venv\Scripts\python.exe.
#>
param([switch]$Install)

$ErrorActionPreference = 'Stop'

if ($Install) {
    $hook = Join-Path (git rev-parse --path-format=absolute --git-path hooks).Trim() 'pre-push'
    if ((Test-Path -LiteralPath $hook) -and -not (Select-String -LiteralPath $hook -SimpleMatch 'tools/pre_push.ps1' -Quiet)) {
        throw "$hook exists and is not this check. Remove it first if it is not needed."
    }
    # LF line endings: Git's sh can't run a hook whose first line ends in CR.
    [IO.File]::WriteAllText($hook, (@(
        '#!/bin/sh'
        '# Installed by tools/pre_push.ps1 -Install: tests what is pushed.'
        '# Skip it once with: git push --no-verify'
        'exec powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools/pre_push.ps1'
    ) -join "`n") + "`n")
    Write-Host "Installed $hook"
    exit 0
}

try {
    # Git may set these for hooks. The worktree's own git calls must not use them.
    foreach ($var in 'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE') {
        Remove-Item "Env:$var" -ErrorAction SilentlyContinue
    }
    $repo = (git rev-parse --show-toplevel).Trim()
    $python = if ($env:QC_PYTHON) { $env:QC_PYTHON } else { Join-Path $repo 'quantum-venv\Scripts\python.exe' }
    if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
        throw "No Python at $python. Make quantum-venv, or set QC_PYTHON to the project venv's python.exe."
    }
    $passedFile = (git rev-parse --path-format=absolute --git-path pre-push-passed.txt).Trim()
    $passed = if (Test-Path -LiteralPath $passedFile) { @(Get-Content -LiteralPath $passedFile) } else { @() }

    # Git gives one line per ref: <local ref> <local sha> <remote ref> <remote sha>.
    # Deleting a branch sends an all-zero local sha; an up-to-date ref, the same sha twice.
    $commits = @([Console]::In.ReadToEnd() -split "`n" | ForEach-Object {
        $ref = $_.Trim() -split ' '
        if ($ref.Count -eq 4 -and $ref[1] -notmatch '^0+$' -and $ref[1] -ne $ref[3]) { $ref[1] }
    } | Select-Object -Unique)

    foreach ($sha in $commits) {
        $short = $sha.Substring(0, 7)
        if ($passed -contains $sha) {
            Write-Host "pre-push: $short passed the tests before."
            continue
        }
        Write-Host "pre-push: testing $short (git push --no-verify skips this)"
        $tree = Join-Path $env:TEMP "qc-pre-push-$([guid]::NewGuid())"
        git worktree add --detach --quiet $tree $sha
        if ($LASTEXITCODE -ne 0) { throw "Could not check out $short into $tree." }
        Push-Location -LiteralPath $tree
        try {
            & $python -m pytest -q -p no:cacheprovider
            if ($LASTEXITCODE -ne 0) { throw "The tests failed on $short." }
        } finally {
            Pop-Location
            git worktree remove --force $tree
            if ($LASTEXITCODE -ne 0) {
                Write-Warning "Could not remove the worktree $tree; delete it, then run: git worktree prune"
            }
        }
        Add-Content -LiteralPath $passedFile -Value $sha -Encoding ascii
        Write-Host "pre-push: $short passed."
    }
} catch {
    Write-Host "pre-push: $_" -ForegroundColor Red
    Write-Host 'Nothing was pushed. Fix it and push again, or skip the tests once with: git push --no-verify'
    exit 1
}
