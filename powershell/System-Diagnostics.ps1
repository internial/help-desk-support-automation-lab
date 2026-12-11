[CmdletBinding()]
param(
    [string]$OutputDirectory = (Join-Path (Get-Location) "reports")
)

$ErrorActionPreference = "Continue"
New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$reportPath = Join-Path $OutputDirectory "system-diagnostics-$timestamp.txt"

"WINDOWS SYSTEM DIAGNOSTICS" | Out-File -FilePath $reportPath -Encoding utf8
"Generated: $(Get-Date)" | Out-File $reportPath -Append -Encoding utf8
"Computer: $env:COMPUTERNAME" | Out-File $reportPath -Append -Encoding utf8
"User: $env:USERNAME (review and redact before sharing)" | Out-File $reportPath -Append -Encoding utf8
"`n--- OPERATING SYSTEM ---" | Out-File $reportPath -Append -Encoding utf8

try {
    Get-CimInstance Win32_OperatingSystem |
        Select-Object Caption, Version, BuildNumber, OSArchitecture, LastBootUpTime |
        Format-List | Out-String | Out-File $reportPath -Append -Encoding utf8
} catch {
    "Could not collect OS details: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
}

"`n--- COMPUTER SYSTEM ---" | Out-File $reportPath -Append -Encoding utf8
try {
    Get-CimInstance Win32_ComputerSystem |
        Select-Object Manufacturer, Model, TotalPhysicalMemory |
        Format-List | Out-String | Out-File $reportPath -Append -Encoding utf8
} catch {
    "Could not collect computer details: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
}

"`n--- DISK SPACE ---" | Out-File $reportPath -Append -Encoding utf8
try {
    Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" |
        Select-Object DeviceID,
            @{Name="SizeGB";Expression={[math]::Round($_.Size / 1GB, 2)}},
            @{Name="FreeGB";Expression={[math]::Round($_.FreeSpace / 1GB, 2)}},
            @{Name="FreePercent";Expression={if ($_.Size) {[math]::Round(($_.FreeSpace / $_.Size) * 100, 1)} else {0}}} |
        Format-Table -AutoSize | Out-String | Out-File $reportPath -Append -Encoding utf8
} catch {
    "Could not collect disk details: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
}

"`n--- TOP MEMORY PROCESSES ---" | Out-File $reportPath -Append -Encoding utf8
try {
    Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 Name, Id,
        @{Name="MemoryMB";Expression={[math]::Round($_.WorkingSet64 / 1MB, 1)}} |
        Format-Table -AutoSize | Out-String | Out-File $reportPath -Append -Encoding utf8
} catch {
    "Could not collect process details: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
}

"`nReport saved to: $reportPath" | Write-Host
