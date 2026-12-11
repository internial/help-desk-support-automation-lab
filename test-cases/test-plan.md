# Test Plan and Results

Record only tests actually performed. Use a disposable test account/device where possible.

| ID | Test | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC-01 | System diagnostics | Run `powershell/System-Diagnostics.ps1` on Windows | Report includes OS, device, disk and process sections | Not run in this macOS session (script is ready; run on Windows) | Not run |
| TC-02 | Network diagnostics | Run `powershell/Network-Diagnostics.ps1` on Windows | Report includes IP configuration, DNS and connectivity results | Not run in this macOS session (script is ready; run on Windows) | Not run |
| TC-03 | Disk monitoring | Run `powershell/Disk-Monitoring.ps1` on Windows | Each fixed disk shows free space and threshold status | Not run in this macOS session (script is ready; run on Windows) | Not run |
| TC-04 | Ticket report | Run `python3 python/ticket_report.py tickets/sample_tickets.csv reports/ticket-report.txt reports/ticket-trends.md` | Totals, category/priority/status counts, open queue, and recommendations are displayed; files created | Report generated successfully and saved to `reports/ticket-report.txt` and `reports/ticket-trends.md` | Pass (local) |
| TC-05 | Inventory data | Open `inventory/device-inventory.csv` in Excel/Sheets and review fields | Asset records and assignment/lifecycle fields are readable | CSV structure validated by `python/validate_lab.py`; includes lifecycle/MDM/Sortly tracking columns (manual visual check still recommended) | Pass (validated) |
| TC-06 | Lab validation | Run `python3 python/validate_lab.py --summary reports/lab-run-summary.md` | Required files/data pass checks and summary is created | All checks passed; summary saved to `reports/lab-run-summary.md` | Pass (local) |

## Defect log

### DEF-001 - Ticket report script failed to run
- **Date:** 2026-12-10
- **Environment:** macOS / Python 3.14.6
- **Area:** `python/ticket_report.py`
- **Steps to reproduce:** Run `python3 python/ticket_report.py tickets/sample_tickets.csv`
- **Expected result:** Ticket summary prints to terminal
- **Actual result:** Script failed with `SyntaxError` due to corrupted escaped quotes in the file
- **Severity/impact:** Medium - reporting automation could not run
- **Root cause:** File content contained invalid escaped quote characters
- **Fix applied:** Rebuilt `python/ticket_report.py` with valid Python, added CSV validation and report/trends output options
- **Retest result:** Pass - script runs and generates `reports/ticket-report.txt` and `reports/ticket-trends.md`

## Evidence to capture (for portfolio)
- Windows PowerShell diagnostic screenshots/output (redacted)
- Jira queue + one fully documented ticket (if Jira test project used)
- Ticket report terminal output screenshot
- Inventory screenshot
- OneDrive/SharePoint troubleshooting screenshots (redacted, if performed)
