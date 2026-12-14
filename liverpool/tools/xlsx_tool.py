#!/usr/bin/env python3
"""Liverpool Method - spreadsheet helper.  SPDX-License-Identifier: Apache-2.0

Lets agents (or humans) create, read and update the Excel workbook without
overwriting edits made by the user.  Needs: pip install openpyxl

Commands
  build   OUT.xlsx --sheet "Name=file.csv" [--sheet ...]   create a workbook from CSV files
  dump    FILE.xlsx [--sheet NAME]                          print sheets as Markdown tables
  set     FILE.xlsx --sheet NAME --id ID --set "Col=Value" [--set ...] [--create]
                                                            update a row found by its first column (ID)
  trace   FILE.xlsx                                         print requirement coverage (computed)
  inspect FILE.xlsx                                         show structure of ANY xlsx (use on reference files)
  export  SRC.xlsx OUT.xlsx --sheet NAME [--sheet ...]     copy the workbook keeping ONLY the named sheets (for deliverables)

Value "@today" is replaced by today's date (YYYY-MM-DD).
"""
import argparse, csv, datetime, sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter

LISTS = {
    "Priority": "High,Medium,Low",
    "Execution Mode": "Auto,Assisted,Guided,Blocked",
    "Plan Status": "Draft,Reviewed,Approved",
    "Result": "Pass,Fail,Blocked,Not run,Pass with observation",
    "Verification": "Pending,Confirmed,Disputed",
    "Severity": "Critical,Major,Minor,Info",
    "Testable": "Yes,Partially,No",
    "Origin": "Stated,Implied",
    "Req Status": "Draft,Confirmed,Rejected",
    "OQ Status": "Open,Answered,Closed",
    "Finding Status": "Open,Accepted,Rejected,Fixed,Closed",
    "Cause": "Test,Catalogue,Spec,System",
    "Human Decision": "Pending,Confirmed exclusion,Include it",
    "Addressed To": "John,Human",
}
HEAD_FILL = PatternFill("solid", fgColor="1F3864")
HEAD_FONT = Font(bold=True, color="FFFFFF")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def today():
    return datetime.date.today().isoformat()


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.reader(f))


def style_sheet(ws, nrows, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill, cell.font, cell.border = HEAD_FILL, HEAD_FONT, BORDER
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    for r in range(2, max(nrows, 2) + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.border = BORDER
    for c in range(1, ncols + 1):
        longest = max((len(str(ws.cell(row=r, column=c).value or "")) for r in range(1, min(nrows, 60) + 1)), default=10)
        ws.column_dimensions[get_column_letter(c)].width = max(12, min(longest + 2, 60))
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:{get_column_letter(ncols)}{max(nrows, 2)}"


def add_validation(ws, headers, nrows):
    last = max(nrows + 200, 300)
    for idx, h in enumerate(headers, start=1):
        if h in LISTS:
            dv = DataValidation(type="list", formula1=f'"{LISTS[h]}"', allow_blank=True)
            ws.add_data_validation(dv)
            col = get_column_letter(idx)
            dv.add(f"{col}2:{col}{last}")
        if h == "Result":
            col = get_column_letter(idx)
            rng = f"{col}2:{col}{last}"
            ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Pass"'], fill=PatternFill("solid", bgColor="C6EFCE", fgColor="C6EFCE")))
            ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Pass with observation"'], fill=PatternFill("solid", bgColor="E2EFDA", fgColor="E2EFDA")))
            ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Fail"'], fill=PatternFill("solid", bgColor="FFC7CE", fgColor="FFC7CE")))
            ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Blocked"'], fill=PatternFill("solid", bgColor="FFEB9C", fgColor="FFEB9C")))


def col_of(headers, name):
    return get_column_letter(headers.index(name) + 1) if name in headers else None


def add_trace_sheet(wb):
    if "Requirements" not in wb.sheetnames or "Test Cases" not in wb.sheetnames:
        return
    tc = wb["Test Cases"]
    th = [c.value for c in tc[1]]
    req_col = col_of(th, "Req ID(s)")
    res_col, ver_col = col_of(th, "Result"), col_of(th, "Verification")
    if not (req_col and res_col and ver_col):
        return
    rq = wb["Requirements"]
    ws = wb.create_sheet("Traceability")
    ws.append(["Req ID", "FDS Ref", "Tests", "Passed (verified)", "Failed", "Coverage"])
    n = rq.max_row
    R = lambda c: f"'Test Cases'!${c}$2:${c}$2000"
    for r in range(2, n + 1):
        a = f"A{r}"
        crit = f'{R(req_col)},"*"&{a}&"*"'
        tests = f"=COUNTIF({crit})"
        passed = (f'=COUNTIFS({crit},{R(res_col)},"Pass",{R(ver_col)},"Confirmed")'
                  f'+COUNTIFS({crit},{R(res_col)},"Pass with observation",{R(ver_col)},"Confirmed")')
        failed = f'=COUNTIFS({crit},{R(res_col)},"Fail")'
        cov = f'=IF(C{r}=0,"NOT COVERED",IF(E{r}>0,"FAIL",IF(D{r}=C{r},"VERIFIED PASS","IN PROGRESS")))'
        ws.append([f"=Requirements!A{r}", f"=Requirements!B{r}", tests, passed, failed, cov])
    style_sheet(ws, n, 6)
    ws.conditional_formatting.add(f"F2:F{n}", CellIsRule(operator="equal", formula=['"NOT COVERED"'], fill=PatternFill("solid", bgColor="FFC7CE", fgColor="FFC7CE")))
    ws.conditional_formatting.add(f"F2:F{n}", CellIsRule(operator="equal", formula=['"VERIFIED PASS"'], fill=PatternFill("solid", bgColor="C6EFCE", fgColor="C6EFCE")))


def cmd_build(a):
    wb = Workbook()
    wb.remove(wb.active)
    for spec in a.sheet:
        name, _, path = spec.partition("=")
        rows = read_csv(path)
        if not rows:
            sys.exit(f"Empty CSV: {path}")
        ws = wb.create_sheet(name[:31])
        for row in rows:
            ws.append(row)
        style_sheet(ws, len(rows), len(rows[0]))
        add_validation(ws, rows[0], len(rows))
    add_trace_sheet(wb)
    wb.save(a.out)
    print(f"Created {a.out} with sheets: {', '.join(wb.sheetnames)}")


def md_table(rows):
    if not rows:
        return "(empty)"
    clean = lambda v: ("" if v is None else str(v)).replace("\n", " <br> ").replace("|", "\\|")
    out = ["| " + " | ".join(clean(c) for c in rows[0]) + " |", "|" + "---|" * len(rows[0])]
    out += ["| " + " | ".join(clean(c) for c in r) + " |" for r in rows[1:]]
    return "\n".join(out)


def cmd_dump(a):
    wb = load_workbook(a.file)
    for ws in wb.worksheets:
        if a.sheet and ws.title != a.sheet:
            continue
        print(f"\n## {ws.title}\n")
        if ws.title == "Traceability":
            print("(live formulas - run the `trace` command to see computed values)")
            continue
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
        rows = [r for r in rows if any(v not in (None, "") for v in r)]
        print(md_table(rows))


def cmd_set(a):
    wb = load_workbook(a.file)
    if a.sheet not in wb.sheetnames:
        sys.exit(f"No sheet '{a.sheet}'. Sheets: {wb.sheetnames}")
    ws = wb[a.sheet]
    headers = [c.value for c in ws[1]]
    target = None
    for r in range(2, ws.max_row + 1):
        if str(ws.cell(row=r, column=1).value).strip() == a.id:
            target = r
            break
    if target is None:
        if not a.create:
            sys.exit(f"ID '{a.id}' not found in '{a.sheet}' (use --create to add it)")
        target = ws.max_row + 1
        ws.cell(row=target, column=1, value=a.id)
        for c in range(1, len(headers) + 1):
            ws.cell(row=target, column=c).alignment = Alignment(wrap_text=True, vertical="top")
            ws.cell(row=target, column=c).border = BORDER
    for item in a.set:
        col, _, val = item.partition("=")
        if col not in headers:
            sys.exit(f"Unknown column '{col}'. Columns: {headers}")
        ws.cell(row=target, column=headers.index(col) + 1, value=today() if val == "@today" else val)
    wb.save(a.file)
    print(f"Updated {a.id} in '{a.sheet}' (row {target})")


def cmd_trace(a):
    wb = load_workbook(a.file)
    rq = [list(r) for r in wb["Requirements"].iter_rows(values_only=True)][1:]
    th_row = [c.value for c in wb["Test Cases"][1]]
    tcs = [dict(zip(th_row, r)) for r in wb["Test Cases"].iter_rows(values_only=True)][1:]
    out = [["Req ID", "FDS Ref", "Tests", "Passed (verified)", "Failed", "Coverage"]]
    for r in rq:
        rid = r[0]
        if not rid:
            continue
        mine = [t for t in tcs if rid in str(t.get("Req ID(s)") or "")]
        ok = sum(1 for t in mine if t.get("Result") in ("Pass", "Pass with observation") and t.get("Verification") == "Confirmed")
        bad = sum(1 for t in mine if t.get("Result") == "Fail")
        cov = "NOT COVERED" if not mine else "FAIL" if bad else "VERIFIED PASS" if ok == len(mine) else "IN PROGRESS"
        out.append([rid, r[1], len(mine), ok, bad, cov])
    print(md_table(out))
    orphans = [t.get("Test ID") for t in tcs if t.get("Test ID") and not t.get("Req ID(s)")]
    if orphans:
        print(f"\nTests with NO requirement link: {', '.join(orphans)}")


def cmd_export(a):
    wb = load_workbook(a.file)
    for n in a.sheet:
        if n not in wb.sheetnames:
            sys.exit(f"No sheet '{n}'. Sheets: {wb.sheetnames}")
    if "Traceability" in a.sheet:
        sys.exit("Traceability holds formulas that depend on other sheets. Put the output of `trace` in the report instead.")
    for name in list(wb.sheetnames):
        if name not in a.sheet:
            del wb[name]
    wb.active = 0
    wb.save(a.out)
    print(f"Exported {a.out} with sheets: {', '.join(wb.sheetnames)}")


def cmd_inspect(a):
    wb = load_workbook(a.file)
    for ws in wb.worksheets:
        print(f"\n### Sheet '{ws.title}'  dimensions={ws.dimensions}  merged={len(ws.merged_cells.ranges)}  freeze={ws.freeze_panes}")
        shown = 0
        for row in ws.iter_rows(values_only=True):
            if any(v not in (None, "") for v in row):
                print("  ", [("" if v is None else str(v))[:40] for v in row])
                shown += 1
                if shown >= 6:
                    break
        widths = {k: round(v.width or 0) for k, v in list(ws.column_dimensions.items())[:12]}
        print("   column widths:", widths)
        dvs = [(str(d.sqref), d.formula1) for d in ws.data_validations.dataValidation][:8]
        if dvs:
            print("   dropdowns:", dvs)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    b = s.add_parser("build"); b.add_argument("out"); b.add_argument("--sheet", action="append", required=True); b.set_defaults(f=cmd_build)
    d = s.add_parser("dump"); d.add_argument("file"); d.add_argument("--sheet"); d.set_defaults(f=cmd_dump)
    t = s.add_parser("set"); t.add_argument("file"); t.add_argument("--sheet", required=True); t.add_argument("--id", required=True)
    t.add_argument("--set", action="append", required=True); t.add_argument("--create", action="store_true"); t.set_defaults(f=cmd_set)
    r = s.add_parser("trace"); r.add_argument("file"); r.set_defaults(f=cmd_trace)
    e = s.add_parser("export"); e.add_argument("file"); e.add_argument("out"); e.add_argument("--sheet", action="append", required=True); e.set_defaults(f=cmd_export)
    i = s.add_parser("inspect"); i.add_argument("file"); i.set_defaults(f=cmd_inspect)
    a = p.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
