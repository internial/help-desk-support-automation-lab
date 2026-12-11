#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
mkdir -p reports

echo "== Corporate IT Support & Automation Lab =="
echo "Root: $ROOT"
echo

echo "[1/4] Python syntax check"
python3 -m py_compile python/ticket_report.py python/validate_lab.py
echo "  OK"

echo "[2/4] Ticket report + trends"
python3 python/ticket_report.py tickets/sample_tickets.csv reports/ticket-report.txt reports/ticket-trends.md

echo "[3/4] Inventory + data validation"
python3 python/validate_lab.py

echo "[4/4] Build run summary"
python3 python/validate_lab.py --summary reports/lab-run-summary.md

echo
echo "Done. Reports written to ./reports"
echo "Note: PowerShell diagnostics require Windows. On Windows run: powershell -ExecutionPolicy Bypass -File .\\scripts\\run_all_windows.ps1"
