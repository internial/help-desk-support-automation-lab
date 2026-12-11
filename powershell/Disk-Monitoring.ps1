[CmdletBinding()]
param(
    [ValidateRange(1, 99)]
    [int]$WarningThresholdPercent = 15,
    [string]$OutputDirectory = (Join-Path (Get-Location) "reports")
)

$ErrorActionPreference = "Continue"
New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$reportPath = Join-Path $OutputDirectory "disk-monitoring-$timestamp.txt"

"DISK CAPACITY CHECK" | Out-File $reportPath -Encoding utf8
"Generated: $(Get-Date)" | Out-File $reportPath -Append -Encoding utf8
"Warning threshold: $WarningThresholdPercent% free" | Out-File $reportPath -Append -Encoding utf8

try {
    $disks = Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3"
    foreach ($disk in $disks) {
        if (-not $disk.Size -or $disk.Size -le 0) { continue }

        $freePercent = [math]::Round(($disk.FreeSpace / $disk.Size) * 100, 1)
        $freeGB = [math]::Round($disk.FreeSpace / 1GB, 2)
        $sizeGB = [math]::Round($disk.Size / 1GB, 2)
        $status = if ($freePercent -lt $WarningThresholdPercent) { "WARNING" } else { "OK" }

        $line = "{0} | {1} GB free of {2} GB | {3}% free | {4}" -f $disk.DeviceID, $freeGB, $sizeGB, $freePercent, $status
        $line | Tee-Object -FilePath $reportPath -Append
    }
} catch {
    "Disk query failed: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
}

"Report saved to: $reportPath" | Write-Host
