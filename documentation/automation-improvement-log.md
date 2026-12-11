# Automation / Process Improvement Log

Simple log for tracking repeat issues and fixing the process.

| Date | Issue seen | Impact | What we changed | Result / next step | Owner |
|---|---|---|---|---|---|
| 2026-03-06 | OneDrive sync/sign-in issues repeated (3 tickets) | Users could not access latest files | Created ticket trend report and standard troubleshooting checklist | Use checklist on first contact; review weekly trend report | IT Support / Automation Team |
| 2026-03-06 | Manual ticket summary was slow and error-prone | Hard to see repeat problems quickly | Added `python/ticket_report.py` and one-command run scripts | Report generates in seconds; flags top categories and open high-priority tickets | IT Support |
| 2026-03-06 | Device replacements not consistently documented | Missing record updates can delay support | Added device lifecycle workflow and inventory tracking fields | Use checklist for issue/replace/return and update MDM/Sortly/inventory records | IT Support / Admin |

## How to use
- Review ticket trends weekly (`python/ticket_report.py ...` or `reports/ticket-trends.md`).
- If the same issue happens repeatedly, document a fix or automate it.
- Share update notes with the team using `documentation/update-communication-template.md`.
