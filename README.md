# Corporate IT Support & Automation Lab

A simple, hands-on portfolio project for a Help Desk / IT Support role. It shows how I would handle support tickets, Windows troubleshooting, device tracking, and basic automation/reporting.

**Built for job skills like:** help desk support, Jira-style ticket documentation, Windows troubleshooting, Microsoft 365/OneDrive/SharePoint support, testing/debugging, recurring-issue reporting, mobile device lifecycle tracking, and clear process documentation.

## What this project shows (plain language)
- **Ticket handling:** sample tickets with issue details, troubleshooting steps, resolution, root cause, and prevention notes.
- **Windows troubleshooting:** PowerShell scripts that collect system, network, and disk info (read-only).
- **Repeat-issue reporting:** Python script that summarizes tickets and points out common problems.
- **Device tracking:** inventory and a simple process for issuing, replacing, and returning devices (including MDM/Sortly record updates).
- **Clear documentation:** runbooks, templates, equipment policy, and test results.

## For hiring managers (quick view)
- **What I actually ran:** an automatic check that passed, plus a ticket summary/trends report that shows common problems and what still needs follow-up.
- **What this shows:** clear ticket notes (problem, steps tried, fix, cause, prevention), Windows troubleshooting scripts, device tracking, and simple process-improvement ideas.
- **Honest note:** this uses **fictional practice data**. Jira/Microsoft 365/device-system items are shown as practice examples unless I did them in a real system.

## Proof (screenshots)

### Automatic check passed
![Automatic check passed](screenshots/macos-auto-check-passed.png)

### Ticket trends (common problems)
![Ticket trends category breakdown](screenshots/ticket-trends-category-breakdown.png)

### Open tickets and recommended actions
![Open tickets and recommended actions](screenshots/ticket-trends-open-tickets-and-recommendations.png)

### Jira ticket example (practice)
![Jira practice ticket example](screenshots/Jira%20%28Practice%20Examples%29/jira-ticket-example-hd-002.png)

### Device tracking list
![Device inventory tracking](screenshots/device-inventory-tracking.png)

## What I actually ran vs. what is practice
| Area | Status | Evidence |
|---|---|---|
| Ticket report + trend summary (Python) | **Ran locally** | `reports/ticket-report.txt`, `reports/ticket-trends.md` |
| Data/file validation + run summary | **Ran locally** | `reports/lab-run-summary.md` |
| Windows diagnostics scripts | **Ready, needs Windows PC** | `powershell/*.ps1`, `scripts/run_all_windows.ps1` |
| Jira ticketing workflow | **Practice/template** (create real screenshots if you use Jira) | `documentation/jira-workflow.md`, `documentation/jira-ticket-template.md` |
| Microsoft 365 / OneDrive / SharePoint exercises | **Practice/template** (needs authorized test account) | `documentation/microsoft-365-lab.md` |
| MDM / Sortly device workflow | **Practice/template** (no live system connected) | `documentation/device-lifecycle-workflow.md`, `inventory/device-inventory.csv` |

> Honesty note: This repo uses **fictional data**. Do not claim real M365/Jira/Intune/Sortly admin work unless you actually did it.

## Quick start (fastest)

### 1) On macOS/Linux (run now)
Runs the checks and creates reports automatically:

```bash
./scripts/run_all_macos.sh
```

### 2) On Windows (best for full portfolio proof)
Runs Windows diagnostics + ticket report:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\run_all_windows.ps1
```

### Manual commands (optional)
```bash
python3 python/ticket_report.py tickets/sample_tickets.csv reports/ticket-report.txt reports/ticket-trends.md
python3 python/validate_lab.py --summary reports/lab-run-summary.md
```

```powershell
.\powershell\System-Diagnostics.ps1
.\powershell\Network-Diagnostics.ps1
.\powershell\Disk-Monitoring.ps1 -WarningThresholdPercent 15
```

Reports are saved to `reports/`. Scripts are read-only diagnostics (they do not change settings). Reports may contain local computer/user info, so review/redact before sharing.

## Best evidence to capture (for job application)
Put screenshots in `screenshots/` (redact personal info):

1. Terminal screenshot showing `./scripts/run_all_macos.sh` completed
2. Screenshot of `reports/ticket-report.txt` or `reports/ticket-trends.md`
3. Screenshot of `tickets/sample_tickets.csv` or a fully documented ticket example
4. Screenshot of `inventory/device-inventory.csv` (device tracking)
5. (If on Windows) PowerShell diagnostic report screenshot
6. (If you have access) Jira ticket/queue screenshot and M365 troubleshooting screenshot

## Repository structure
```text
powershell/       Windows diagnostic scripts (read-only)
python/           Ticket report + validation scripts
scripts/          One-command run scripts (macOS/Windows)
inventory/        Fictional device inventory
tickets/          Fictional support tickets with resolution notes
test-cases/       Test plan, results, and defect log
documentation/    Runbooks, templates, policy, and workflow docs
reports/          Generated reports (local)
screenshots/      Your screenshots for portfolio evidence
```

## Job-skill mapping
- **Help Desk support & ticket documentation:** `tickets/sample_tickets.csv`, `documentation/jira-ticket-template.md`, `documentation/jira-workflow.md`
- **Troubleshooting (Windows/network/disk):** `powershell/`, `documentation/troubleshooting-guide.md`
- **Microsoft 365 / OneDrive / SharePoint support:** `documentation/microsoft-365-lab.md`
- **Testing, debugging, and improvements:** `test-cases/test-plan.md` (includes a real bug fix log), `python/`
- **Recurring issues / automation opportunities:** `python/ticket_report.py`, `reports/ticket-trends.md`, `documentation/automation-improvement-log.md`
- **Mobile device / MDM / Sortly / equipment policy:** `documentation/device-lifecycle-workflow.md`, `documentation/equipment-policy.md`, `inventory/device-inventory.csv`
- **Communicating updates clearly:** `documentation/update-communication-template.md`

## Security and privacy
- Use fictional names and data only.
- Never commit passwords, tokens, personal data, or real company data.
- Redact usernames, device names, IP addresses, serials, and emails before sharing reports/screenshots.
- Mark simulated work clearly.

## Project status checklist
- [x] Python ticket report + trends generated locally
- [x] Validation/run summary generated locally
- [x] Ticket examples include troubleshooting/resolution/prevention notes
- [x] Device lifecycle and equipment policy docs added
- [ ] Run and capture Windows PowerShell diagnostics (needs Windows)
- [ ] Create Jira test project/screenshots (needs Jira access)
- [ ] Complete M365/OneDrive/SharePoint screenshots (needs authorized test account)
- [ ] Add screenshots to `screenshots/` and tailor README claims to what you actually did
