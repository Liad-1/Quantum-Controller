# Installing the lab PC runner hook

`tools/lab_pc_job_hook.ps1` is a script that the lab PC's GitHub runner runs
before every job. It lets a job run only if the job comes from `master`, or if
the owner approved its run in the `master` environment. Anything else, such as
a workflow in a collaborator's branch, fails before its first step.

The runner uses a copy of the script kept on the lab PC, in a folder only
administrators can change, so a branch cannot change or skip it. This guide
installs that copy. Merging the script into the repository does not install it.

Do every step on the lab PC (`PANFIL-LAB`), in **PowerShell run as
Administrator**, in order.

## 1. Download the script and check it

This downloads the script from an exact commit, not from a branch, so a later
push cannot change what you install. It stops if the file is not the expected
one.

```powershell
$dir  = 'C:\ProgramData\Lab PC Runner Hooks'
$hook = Join-Path $dir 'lab_pc_job_hook.ps1'
New-Item -ItemType Directory -Force $dir | Out-Null

[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Invoke-WebRequest -UseBasicParsing -OutFile $hook `
  'https://raw.githubusercontent.com/Liad-1/Quantum-Controller/c06a77994d40944cd141669953ea1d995f523a1b/tools/lab_pc_job_hook.ps1'

$sha = (Get-FileHash $hook -Algorithm SHA256).Hash
if ($sha -ne '12DB3DCAD4E16EA49B61F22172533977F960BFB415C3AA4B50A012B11A0DD011') {
  Remove-Item $hook; throw "Wrong file (hash $sha). Not installed."
}
'Hook downloaded and verified.'
```

## 2. Lock the folder

Administrators and SYSTEM may change it. The runner's account,
NETWORK SERVICE, may only read and run it.

```powershell
icacls $dir /inheritance:r /grant:r '*S-1-5-32-544:(OI)(CI)F' '*S-1-5-18:(OI)(CI)F' '*S-1-5-20:(OI)(CI)RX'
```

## 3. Point the runner at the script

This finds the runner's folder from its Windows service and adds one line to
its `.env` file.

```powershell
$svc = Get-CimInstance Win32_Service | Where-Object Name -like 'actions.runner.*'
$svc | Select-Object Name, State, StartName, PathName     # should be one service, run as NETWORK SERVICE
$runnerDir = Split-Path (Split-Path ($svc.PathName.Trim('"') -replace '"? .*$', '')) -Parent
$envFile = Join-Path $runnerDir '.env'
"Runner folder: $runnerDir"

$line = "ACTIONS_RUNNER_HOOK_JOB_STARTED=$hook"
if (-not (Select-String -Path $envFile -SimpleMatch $line -Quiet -ErrorAction SilentlyContinue)) {
  Add-Content -Path $envFile -Value "`r`n$line" -Encoding ascii
}
Get-Content $envFile
```

The output should end with:

```
ACTIONS_RUNNER_HOOK_JOB_STARTED=C:\ProgramData\Lab PC Runner Hooks\lab_pc_job_hook.ps1
```

Keep the lines that were already in `.env`, such as `LANG=...`.

If the folder it prints looks wrong, use the folder where `config.cmd` was
run when the runner was set up: it holds `.runner`, `.env` and `bin\`.

## 4. Restart the runner

```powershell
Restart-Service $svc.Name
Get-Service $svc.Name     # Status: Running
```

## 5. Check that it works

1. **It refuses a job.** Re-run the hook test on the `hook-test/refuse` branch
   (from any computer with `gh`: `gh run rerun 51606555356`, or **Re-run all
   jobs** on that run in the Actions tab). The probe job should now have a
   **Set up runner** step with `Job check: ...` and
   `The lab PC refused this job`, and the **Verify** job should pass.
2. **It allows an approved job.** Approve a waiting gate run (Test and Merge to
   Master). Its log should say
   `Allowed: Liad-1 approved this run in the master environment.`, and the
   tests should run.

## If something goes wrong

- **Every job is refused:** the job's **Set up runner** step says why. For
  example, the lab PC could not reach GitHub's API, which the hook reads
  without a token (60 requests an hour).
- **To turn the hook off:** delete the `ACTIONS_RUNNER_HOOK_JOB_STARTED` line
  from the runner's `.env`, then `Restart-Service` the runner.

## When the script changes

Whenever `tools/lab_pc_job_hook.ps1` changes on master, repeat step 1 with the
new commit's URL and the new file's SHA-256, then restart the runner (step 4).
To get the hash of the file at a commit, on a computer with the repository:

```sh
git show <commit>:tools/lab_pc_job_hook.ps1 | shasum -a 256
```
