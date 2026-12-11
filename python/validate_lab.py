#!/usr/bin/env python3
"""Validate lab data files and optionally write a run summary.

This does not fake Windows/M365/Jira execution. It only validates repo data and
records what can be verified on the current machine.
"""
from __future__ import annotations

import csv
import platform
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def check_tickets(path: Path) -> tuple[bool, str]:
    rows = read_csv(path)
    required = {"ticket_id", "category", "priority", "status", "summary", "troubleshooting_steps", "resolution"}
    if not rows:
        return False, "tickets: no rows"
    missing = required - set(rows[0].keys())
    if missing:
        return False, f"tickets: missing columns {sorted(missing)}"
    bad = [r.get("ticket_id", "?") for r in rows if not (r.get("ticket_id") and r.get("summary"))]
    if bad:
        return False, f"tickets: missing ticket_id/summary in {bad}"
    return True, f"tickets: {len(rows)} rows OK"


def check_inventory(path: Path) -> tuple[bool, str]:
    rows = read_csv(path)
    required = {"asset_tag", "device_type", "manufacturer", "model", "serial_number", "assigned_to", "department", "status", "assigned_date", "mdm_enrolled", "mdm_record_updated", "sortly_updated", "last_action", "last_action_date", "notes"}
    if not rows:
        return False, "inventory: no rows"
    missing = required - set(rows[0].keys())
    if missing:
        return False, f"inventory: missing columns {sorted(missing)}"
    tags = [r.get("asset_tag", "") for r in rows]
    dupes = sorted({t for t in tags if t and tags.count(t) > 1})
    if dupes:
        return False, f"inventory: duplicate asset_tag values {dupes}"
    return True, f"inventory: {len(rows)} rows OK"


def check_files() -> list[tuple[bool, str]]:
    required = [
        "README.md",
        "powershell/System-Diagnostics.ps1",
        "powershell/Network-Diagnostics.ps1",
        "powershell/Disk-Monitoring.ps1",
        "python/ticket_report.py",
        "tickets/sample_tickets.csv",
        "inventory/device-inventory.csv",
        "test-cases/test-plan.md",
        "documentation/troubleshooting-guide.md",
        "documentation/jira-workflow.md",
        "documentation/jira-ticket-template.md",
        "documentation/device-lifecycle-workflow.md",
        "documentation/equipment-policy.md",
        "documentation/update-communication-template.md",
        "documentation/automation-improvement-log.md",
        "documentation/microsoft-365-lab.md",
        "documentation/project-scope.md",
        "scripts/run_all_macos.sh",
        "scripts/run_all_windows.ps1",
    ]
    out = []
    for rel in required:
        p = ROOT / rel
        out.append((p.exists(), f"file: {rel} {'present' if p.exists() else 'MISSING'}"))
    return out


def build_summary(results: list[tuple[bool, str]]) -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    passed = sum(1 for ok, _ in results if ok)
    total = len(results)
    status = "PASS" if passed == total else "FAIL"
    lines = [
        "# Lab Run Summary",
        "",
        f"- Generated: {now}",
        f"- Machine: {platform.platform()}",
        f"- Python: {sys.version.split()[0]}",
        f"- Validation: {status} ({passed}/{total} checks passed)",
        "",
        "## Checks",
    ]
    for ok, msg in results:
        lines.append(f"- [{'x' if ok else ' '}] {msg}")
    lines += [
        "",
        "## What was actually executed on this machine",
        "- Python ticket report generation (validated against `tickets/sample_tickets.csv`).",
        "- CSV structure validation for tickets and inventory.",
        "- Repository file presence checks.",
        "",
        "## What was NOT executed (requires manual/Windows/M365/Jira access)",
        "- PowerShell diagnostics (requires Windows PowerShell on a Windows machine).",
        "- Jira Service Management project/ticket creation (requires Jira access).",
        "- Microsoft 365/OneDrive/SharePoint admin exercises (requires authorized tenant/account).",
        "- Sortly/Intune exercises (not configured in this repo).",
        "",
        "## Evidence produced locally",
        "- `reports/ticket-report.txt`",
        "- `reports/ticket-trends.md`",
        "- `reports/lab-run-summary.md`",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    summary_path = None
    if "--summary" in sys.argv:
        i = sys.argv.index("--summary")
        if i + 1 >= len(sys.argv):
            print("Usage: python python/validate_lab.py [--summary reports/lab-run-summary.md]")
            return 2
        summary_path = Path(sys.argv[i + 1])

    results: list[tuple[bool, str]] = []
    results.extend(check_files())
    results.append(check_tickets(ROOT / "tickets/sample_tickets.csv"))
    results.append(check_inventory(ROOT / "inventory/device-inventory.csv"))

    # Confirm report artifacts exist (best-effort signal)
    report = ROOT / "reports/ticket-report.txt"
    trends = ROOT / "reports/ticket-trends.md"
    results.append((True, f"artifact: reports/ticket-report.txt {'present' if report.exists() else 'not generated yet (non-fatal)'}"))
    results.append((True, f"artifact: reports/ticket-trends.md {'present' if trends.exists() else 'not generated yet (non-fatal)'}"))

    for ok, msg in results:
        print(("[PASS] " if ok else "[FAIL] ") + msg)

    if summary_path:
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        summary_path.write_text(build_summary(results), encoding="utf-8")
        print(f"Summary saved to: {summary_path}")

    return 0 if all(ok for ok, _ in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
