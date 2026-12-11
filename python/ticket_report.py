#!/usr/bin/env python3
"""Summarize a CSV of fictional IT support tickets and flag trends."""
from __future__ import annotations

import csv
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


def parse_date(value: str) -> datetime | None:
    value = (value or "").strip()
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def build_report(rows: list[dict[str, str]], source: str) -> str:
    categories = Counter((r.get("category") or "Uncategorized").strip() for r in rows)
    priorities = Counter((r.get("priority") or "Unspecified").strip() for r in rows)
    statuses = Counter((r.get("status") or "Unspecified").strip() for r in rows)

    open_statuses = {"open", "in progress", "waiting for user", "replacement pending"}
    open_rows = [r for r in rows if (r.get("status") or "").strip().lower() in open_statuses]
    high_open = [r for r in open_rows if (r.get("priority") or "").strip().lower() == "high"]

    lines: list[str] = []
    lines.append("IT SUPPORT TICKET SUMMARY")
    lines.append("=" * 32)
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Source: {source}")
    lines.append(f"Total tickets: {len(rows)}")
    lines.append(f"Open/In-progress tickets: {len(open_rows)}")
    lines.append(f"High-priority open tickets: {len(high_open)}")

    lines.append("")
    lines.append("By category:")
    for label, count in categories.most_common():
        lines.append(f"  {label}: {count}")

    lines.append("")
    lines.append("By priority:")
    for label, count in priorities.most_common():
        lines.append(f"  {label}: {count}")

    lines.append("")
    lines.append("By status:")
    for label, count in statuses.most_common():
        lines.append(f"  {label}: {count}")

    if categories:
        top_category, count = categories.most_common(1)[0]
        lines.append("")
        lines.append(f"Most frequent category: {top_category} ({count} tickets)")

    if open_rows:
        lines.append("")
        lines.append("Open ticket queue (needs follow-up):")
        for r in open_rows:
            lines.append(
                f"  - {r.get('ticket_id','?')} [{r.get('priority','?')}] {r.get('category','?')}: {r.get('summary','').strip()}"
            )

    lines.append("")
    lines.append("Recommended actions:")
    recommendations = build_recommendations(categories, rows)
    for rec in recommendations:
        lines.append(f"  - {rec}")

    return "\n".join(lines) + "\n"


def build_recommendations(categories: Counter[str], rows: list[dict[str, str]]) -> list[str]:
    recs: list[str] = []
    top = categories.most_common(2)
    for name, count in top:
        if name.lower() == "onedrive" and count >= 2:
            recs.append("OneDrive recurring issue: create a standard sync/sign-in checklist and share a self-help guide; review storage/sync policies.")
        elif name.lower() == "networking" and count >= 2:
            recs.append("Networking recurring issue: document VPN/DNS checks, confirm ISP/network status first, and escalate patterns to network/admin team.")
        elif name.lower() == "sharepoint" and count >= 1:
            recs.append("SharePoint access issue: verify correct site/account/permissions with least-privilege access and document approval.")
        elif name.lower() == "outlook" and count >= 1:
            recs.append("Outlook sign-in issue: check cached credentials/MFA prompts and confirm account status before reinstalling.")
        elif name.lower() == "hardware" and count >= 1:
            recs.append("Hardware issue: track spare devices and replacement turnaround; update inventory/asset records on issue/return.")
    if not recs:
        recs.append("No dominant trend detected. Continue documenting resolutions and review weekly.")
    recs.append("For every ticket, record root cause, resolution, user confirmation, and prevention notes.")
    # de-dupe while preserving order
    seen = set()
    out = []
    for r in recs:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return out


def build_trends_md(rows: list[dict[str, str]], source: str) -> str:
    categories = Counter((r.get("category") or "Uncategorized").strip() for r in rows)
    priorities = Counter((r.get("priority") or "Unspecified").strip() for r in rows)
    statuses = Counter((r.get("status") or "Unspecified").strip() for r in rows)
    open_statuses = {"open", "in progress", "waiting for user", "replacement pending"}
    open_rows = [r for r in rows if (r.get("status") or "").strip().lower() in open_statuses]
    high_open = [r for r in open_rows if (r.get("priority") or "").strip().lower() == "high"]

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines: list[str] = []
    lines.append("# Ticket Trends & Automation Opportunities")
    lines.append("")
    lines.append(f"- Generated: {now}")
    lines.append(f"- Source: `{source}`")
    lines.append(f"- Total tickets: {len(rows)}")
    lines.append(f"- Open/In-progress: {len(open_rows)}")
    lines.append(f"- High-priority open: {len(high_open)}")
    lines.append("")
    lines.append("## Category breakdown")
    lines.append("| Category | Count |")
    lines.append("|---|---:|")
    for label, count in categories.most_common():
        lines.append(f"| {label} | {count} |")
    lines.append("")
    lines.append("## Priority breakdown")
    lines.append("| Priority | Count |")
    lines.append("|---|---:|")
    for label, count in priorities.most_common():
        lines.append(f"| {label} | {count} |")
    lines.append("")
    lines.append("## Status breakdown")
    lines.append("| Status | Count |")
    lines.append("|---|---:|")
    for label, count in statuses.most_common():
        lines.append(f"| {label} | {count} |")

    lines.append("")
    lines.append("## Open tickets needing follow-up")
    if not open_rows:
        lines.append("- None")
    else:
        lines.append("| Ticket | Priority | Category | Summary | Assigned To |")
        lines.append("|---|---|---|---|---|")
        for r in open_rows:
            lines.append(
                f"| {r.get('ticket_id','')} | {r.get('priority','')} | {r.get('category','')} | {r.get('summary','').strip()} | {r.get('assigned_to','')} |"
            )

    lines.append("")
    lines.append("## Recurring issues and recommended actions")
    for rec in build_recommendations(categories, rows):
        lines.append(f"- {rec}")

    lines.append("")
    lines.append("## Ticket detail log (evidence of documentation)")
    lines.append("| Ticket | Category | Priority | Status | Root cause | Resolution | Prevention |")
    lines.append("|---|---|---|---|---|---|---|")
    for r in rows:
        lines.append(
            "| {id} | {cat} | {pri} | {status} | {rc} | {res} | {prev} |".format(
                id=r.get("ticket_id", ""),
                cat=r.get("category", ""),
                pri=r.get("priority", ""),
                status=r.get("status", ""),
                rc=(r.get("root_cause", "") or "").strip().replace("|", "/"),
                res=(r.get("resolution", "") or "").strip().replace("|", "/"),
                prev=(r.get("prevention", "") or "").strip().replace("|", "/"),
            )
        )

    lines.append("")
    lines.append("## Notes")
    lines.append("- This report is generated from fictional sample ticket data for portfolio/demo use.")
    lines.append("- In a real environment, review trends weekly and escalate recurring/high-impact issues to the Automation/Systems team.")
    return "\n".join(lines) + "\n"


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    csv_arg = args[0] if len(args) > 0 else "tickets/sample_tickets.csv"
    out_arg = args[1] if len(args) > 1 else None
    trends_arg = args[2] if len(args) > 2 else None

    # Also support --trends <path>
    if "--trends" in sys.argv:
        i = sys.argv.index("--trends")
        if i + 1 < len(sys.argv):
            trends_arg = sys.argv[i + 1]

    csv_path = Path(csv_arg)
    if not csv_path.is_file():
        print(f"File not found: {csv_path}")
        print("Usage: python python/ticket_report.py [tickets.csv] [report.txt] [trends.md]")
        return 1

    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        print("No tickets found.")
        return 0

    required = {"ticket_id", "category", "priority", "status"}
    missing = required - set(rows[0].keys())
    if missing:
        print("Missing required columns: " + ", ".join(sorted(missing)))
        return 1

    report = build_report(rows, str(csv_path))
    print(report, end="")

    if out_arg:
        out_path = Path(out_arg)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report, encoding="utf-8")
        print(f"Report saved to: {out_path}")

    if trends_arg:
        trends_path = Path(trends_arg)
        trends_path.parent.mkdir(parents=True, exist_ok=True)
        trends_path.write_text(build_trends_md(rows, str(csv_path)), encoding="utf-8")
        print(f"Trends report saved to: {trends_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
