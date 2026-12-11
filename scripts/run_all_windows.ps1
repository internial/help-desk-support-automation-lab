[CmdletBinding()]
param(
    [int]$DiskWarningThresholdPercent = 15
)

$ErrorActionPreference = "Continue"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
New-Item -ItemType Directory -Path (Join-Path $Root "reports") -Force | Out-Null

Write-Host "== Corporate IT Support & Automation Lab ==" -ForegroundColor Cyan
Write-Host "Root: $Root"
Write-Host ""

Write-Host "[1/5] System diagnostics"
& (Join-Path $Root "powershell/System-Diagnostics.ps1") -OutputDirectory (Join-Path $Root "reports")

Write-Host "[2/5] Network diagnostics"
& (Join-Path $Root "powershell/Network-Diagnostics.ps1") -OutputDirectory (Join-Path $Root "reports")

Write-Host "[3/5] Disk monitoring"
& (Join-Path $Root "powershell/Disk-Monitoring.ps1") -WarningThresholdPercent $DiskWarningThresholdPercent -OutputDirectory (Join-Path $Root "reports")

Write-Host "[4/5] Ticket report (requires Python)"
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { $python = Get-Command python3 -ErrorAction SilentlyContinue }
if ($python) {
    & $python.Source (Join-Path $Root "python/ticket_report.py") (Join-Path $Root "tickets/sample_tickets.csv") (Join-Path $Root "reports/ticket-report.txt") (Join-Path $Root "reports/ticket-trends.md")
} else {
    Write-Warning "Python not found. Skipping ticket report. Install Python 3.9+ and rerun."
}

Write-Host "[5/5] Lab validation summary (requires Python)"
if ($python) {
    & $python.Source (Join-Path $Root "python/validate_lab.py") --summary (Join-Path $Root "reports/lab-run-summary.md")
} else {
    Write-Warning "Python not found. Skipping validation summary."
}

Write-Host ""
Write-Host "Done. Reports written to .\reports" -ForegroundColor Green
Write-Host "Review/redact reports before sharing (they may contain usernames, device names, IPs)."
