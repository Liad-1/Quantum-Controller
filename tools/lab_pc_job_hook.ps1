# Lab PC runner hook: runs before every job the Lab-PC runner picks up
# (ACTIONS_RUNNER_HOOK_JOB_STARTED). A non-zero exit fails the job before any
# of its steps run.
#
# Any collaborator who can push a branch can add a workflow that targets the
# lab PC, and GitHub cannot limit that for a personal-account repository.
# This hook lives on the lab PC, outside the repository, so a branch cannot
# change it. It lets a job run only if:
#   * it comes from master (push, manual run or schedule). master only holds
#     commits that passed the gate with the owner's approval, or
#   * the owner approved its workflow run in the master environment, as every
#     gate run needs.
# Anything else, such as a workflow added in a collaborator's branch, is refused.
#
# It reads the run's approvals from the public API without a token
# (60 requests an hour from the lab PC, one per job).
#
# One-time setup on the lab PC, in an administrator PowerShell:
#   1. Copy this file to a folder that only administrators can change:
#        $dir = 'C:\ProgramData\Lab PC Runner Hooks'
#        New-Item -ItemType Directory -Force $dir | Out-Null
#        Copy-Item .\tools\lab_pc_job_hook.ps1 $dir
#        icacls $dir /inheritance:r /grant:r '*S-1-5-32-544:(OI)(CI)F' '*S-1-5-18:(OI)(CI)F' '*S-1-5-20:(OI)(CI)RX'
#      (Administrators and SYSTEM may change it; the runner, NETWORK SERVICE,
#      may only read and run it.)
#   2. Add this line to the .env file in the runner's folder (where
#      config.cmd is), then restart the runner service:
#        ACTIONS_RUNNER_HOOK_JOB_STARTED=C:\ProgramData\Lab PC Runner Hooks\lab_pc_job_hook.ps1
#   3. Copy the file again whenever this script changes on master.
# The hook's output is in each job's "Set up runner" step.

$ErrorActionPreference = 'Stop'
$Owner = 'Liad-1'
$Repo = 'Liad-1/Quantum-Controller'
$TrustedMasterEvents = @('push', 'workflow_dispatch', 'schedule')

function Deny([string]$why) {
  Write-Host "::error::The lab PC refused this job: $why"
  exit 1
}

Write-Host "Job check: $env:GITHUB_REPOSITORY, $env:GITHUB_WORKFLOW_REF, event $env:GITHUB_EVENT_NAME, ref $env:GITHUB_REF, run $env:GITHUB_RUN_ID, by $env:GITHUB_TRIGGERING_ACTOR"

if ($env:GITHUB_REPOSITORY -ne $Repo) {
  Deny "it is from $env:GITHUB_REPOSITORY, not $Repo."
}

if ($env:GITHUB_REF -eq 'refs/heads/master' -and $TrustedMasterEvents -contains $env:GITHUB_EVENT_NAME) {
  Write-Host "Allowed: a workflow from master."
  exit 0
}

if (-not $env:GITHUB_RUN_ID) {
  Deny "the runner did not give a run id."
}

# Windows PowerShell 5.1 may not offer TLS 1.2 by default.
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

$uri = "https://api.github.com/repos/$Repo/actions/runs/$($env:GITHUB_RUN_ID)/approvals"
try {
  $approvals = Invoke-RestMethod -Uri $uri -Headers @{
    'User-Agent' = 'lab-pc-job-hook'
    'Accept'     = 'application/vnd.github+json'
  }
} catch {
  Deny "could not read the run's approvals from GitHub ($($_.Exception.Message)). Re-run the job."
}

$byOwner = @($approvals | Where-Object {
  $_.state -eq 'approved' -and $_.user.login -eq $Owner -and
  @($_.environments | ForEach-Object { $_.name }) -contains 'master'
})
if ($byOwner.Count -gt 0) {
  Write-Host "Allowed: $Owner approved this run in the master environment."
  exit 0
}

Deny ("it is not from master and $Owner has not approved its run. " +
      "Only workflows on master, or runs the owner approved in the master environment, may use the lab PC.")
