[CmdletBinding()]
param(
    [string[]]$TestHosts = @("1.1.1.1", "example.com"),
    [string]$OutputDirectory = (Join-Path (Get-Location) "reports")
)

$ErrorActionPreference = "Continue"
New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$reportPath = Join-Path $OutputDirectory "network-diagnostics-$timestamp.txt"

"NETWORK DIAGNOSTICS" | Out-File $reportPath -Encoding utf8
"Generated: $(Get-Date)" | Out-File $reportPath -Append -Encoding utf8
"`n--- IP CONFIGURATION ---" | Out-File $reportPath -Append -Encoding utf8
try {
    Get-NetIPConfiguration | Format-List InterfaceAlias, IPv4Address, IPv4DefaultGateway, DNSServer |
        Out-String | Out-File $reportPath -Append -Encoding utf8
} catch {
    "Get-NetIPConfiguration failed: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
}

"`n--- DNS AND CONNECTIVITY TESTS ---" | Out-File $reportPath -Append -Encoding utf8
foreach ($hostName in $TestHosts) {
    "`nTarget: $hostName" | Out-File $reportPath -Append -Encoding utf8
    try {
        Resolve-DnsName -Name $hostName -ErrorAction Stop |
            Select-Object Name, Type, IPAddress |
            Format-Table -AutoSize | Out-String |
            Out-File $reportPath -Append -Encoding utf8
    } catch {
        "DNS lookup failed: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
    }

    try {
        Test-NetConnection -ComputerName $hostName -InformationLevel Detailed |
            Select-Object ComputerName, RemoteAddress, NameResolutionSucceeded, PingSucceeded, TcpTestSucceeded |
            Format-List | Out-String | Out-File $reportPath -Append -Encoding utf8
    } catch {
        "Connectivity test failed: $($_.Exception.Message)" | Out-File $reportPath -Append -Encoding utf8
    }
}

"`nReport saved to: $reportPath" | Write-Host
