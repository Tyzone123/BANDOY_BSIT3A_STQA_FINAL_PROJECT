import csv
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
XML = ROOT / "TEST_REPORTS" / "junit.xml"
CATALOG = ROOT / "TEST_CASES" / "test_case_catalog.csv"
SUMMARY = ROOT / "DOCUMENTATION" / "Execution Summary.md"
pattern = re.compile(r"TC-(?:LOGIN|PROD|CART|CHK|OVR|ORD|LOGOUT)-\d{3}")
results = {}
for case in ET.parse(XML).iter("testcase"):
    match = pattern.search(case.attrib.get("name", ""))
    if not match:
        continue
    case_id = match.group(0)
    failed = case.find("failure") is not None or case.find("error") is not None
    skipped = case.find("skipped") is not None
    status = "FAIL" if failed else "SKIP" if skipped else "PASS"
    detail = case.find("failure")
    if detail is None:
        detail = case.find("error")
    results[case_id] = (status, detail.attrib.get("message", "")[:240] if detail is not None else "")
with CATALOG.open(newline="", encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
for row in rows:
    status, detail = results.get(row["Test Case ID"], ("NOT RUN", "No matching JUnit case"))
    row["Status"] = status
    row["Actual Result"] = (
        "Assertions passed; see HTML report." if status == "PASS"
        else f"Failure: {detail}" if status == "FAIL"
        else "Skipped by pytest." if status == "SKIP" else "No execution result."
    )
    row["Remarks"] = (
        "Confirmed problem_user image-source reuse; see BUG_REPORTS/Issue Log.md."
        if row["Test Case ID"] == "TC-PROD-015" and status == "FAIL"
        else "Recorded from JUnit XML; investigate failures before classifying defects."
    )
with CATALOG.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
passed = sum(row["Status"] == "PASS" for row in rows)
failed = sum(row["Status"] == "FAIL" for row in rows)
skipped = sum(row["Status"] == "SKIP" for row in rows)
not_run = sum(row["Status"] == "NOT RUN" for row in rows)
denominator = passed + failed
rate = f"{passed / denominator * 100:.2f}%" if denominator else "N/A"
summary = f"""# Execution Summary

Source: TEST_REPORTS/junit.xml; full report: TEST_REPORTS/test_report.html.

- Catalog cases: {len(rows)}
- Passed: {passed}
- Failed: {failed}
- Skipped: {skipped}
- Not reported: {not_run}
- Pass rate (skipped excluded): {rate}

Formula: passed / (passed + failed) * 100. Skipped cases are excluded. Review failures and classify as app defect, documented special-account behavior, or test/environment issue before filing a bug.
"""
SUMMARY.write_text(summary, encoding="utf-8")
print(summary)