# Basic Windows Troubleshooting Runbook

## 1. Intake
Record the affected user (use fictional details in this lab), device, location, symptoms, start time, business impact, recent changes, and exact error message.

## 2. Network connectivity
1. Check Wi-Fi or Ethernet connection.
2. Run `ipconfig /all`.
3. Check the default gateway with `ipconfig`.
4. Test the gateway with `ping <gateway-address>`.
5. Test DNS with `nslookup example.com`.
6. Run `Network-Diagnostics.ps1`.
7. Record results and escalate if the issue appears to be network-wide.

## 3. Low disk space
1. Check available space in File Explorer.
2. Run `Disk-Monitoring.ps1`.
3. Identify large files using approved tools.
4. Do not delete user files without authorization.
5. Record before/after free space and user confirmation.

## 4. Slow workstation
1. Ask when the issue began and whether it affects one application or the whole device.
2. Check Task Manager for CPU, memory, and disk utilization.
3. Run `System-Diagnostics.ps1`.
4. Review recent updates or software changes.
5. Document evidence and escalate when needed.

## 5. Ticket closure
Document symptoms, scope, diagnostic steps, findings, resolution, user confirmation, and prevention recommendations. Do not include passwords or authentication secrets.
