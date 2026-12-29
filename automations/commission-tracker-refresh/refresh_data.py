#!/usr/bin/env python3
"""Refresh the Data tab of a personal commission tracker workbook from your CRM.

A plain .xlsx cannot call the CRM, so a refresh is two steps:

  1. Print the query (python3 refresh_data.py --print-soql), run it read-only
     through whatever CRM query tool you have, and save the JSON result to a
     file, e.g. sf_records.json. If the result says "done": false, fetch the
     rest and merge before step 2 (the script refuses partial results).

  2. python3 refresh_data.py --records sf_records.json --workbook tracker.xlsx

The script replaces the Data rows (row 5 down), keeps every "Count as held"
flag and Note you set by hand (matched by Opp ID), rewrites the four formula
columns M:P for each row, stamps "Last refreshed", backs up the old file, and
recalculates if an xlsx recalc tool is available. Other tabs read Data through
formulas, so they update on their own.

Field mapping is set in config.json (see config.example.json):
  Id -> A Opp ID, Name -> B, Stage -> C, CreatedDate -> D,
  <HELD_DATE_FIELD> -> E Held date, <FIRST_MEETING_FIELD> -> F, Amount -> G,
  <PIPELINE_SOURCE_FIELD> -> H, CloseDate -> I, <LOSS_REASON_FIELD> -> J,
  K Count as held? (Y/N, default Y), L Note, M:P formulas.
Held = the opportunity reached the held stage in the month, credited by your
attribution field (<ATTRIBUTION_FIELD>), not by pipeline source.
"""
import argparse, json, shutil, subprocess, os, sys
from datetime import datetime, date
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.environ.get("TRACKER_CONFIG", os.path.join(HERE, "config.json"))))
F = CFG["fields"]
SOURCED = CFG.get("sourced_value", "BDR")
SOQL = (
    f"SELECT Id, Name, StageName, CreatedDate, {F['held_date']}, "
    f"{F['first_meeting']}, Amount, {F['pipeline_source']}, CloseDate, "
    f"{F['loss_reason']}, IsWon FROM Opportunity "
    f"WHERE {F['attribution']} = '{CFG['crm_user_id']}' {CFG.get('extra_where', '')} "
    f"AND (CreatedDate >= {CFG['start']} OR {F['held_date']} >= {CFG['start']} OR IsWon = true) "
    "ORDER BY CreatedDate LIMIT 2000"
)
ET = ZoneInfo("America/New_York")
FIRST_ROW, LAST_ROW = 5, 2004          # formula ranges on other tabs cover this
GHOST = CFG.get("no_show_loss_reason", "")
GHOST_NOTE = "Loss reason says no meeting held, but it reached the held stage. Counted as held; confirm."


def _dt(s):
    if not s:
        return None
    return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(
        tzinfo=ZoneInfo("UTC")).astimezone(ET).replace(tzinfo=None)


def _d(s):
    return datetime.strptime(s, "%Y-%m-%d") if s else None


def load_records(path):
    t = open(path).read()
    d = json.loads(t[t.find("{"):t.rfind("}") + 1])
    if not d.get("done", True):
        sys.exit("Salesforce result is partial (done=false); merge all pages first.")
    return d["records"]


def formula_cells(r):
    return {
        13: f'=IF(AND(E{r}<>"",K{r}="Y"),DATE(YEAR(E{r}),MONTH(E{r}),1),"")',
        14: f'=IF(C{r}="Closed Won","Y","N")',
        15: f'=IF(AND(N{r}="Y",H{r}="{SOURCED}",I{r}<>""),DATE(YEAR(I{r}),MONTH(I{r}),1),"")',
        16: (f'=IF(M{r}="","",IF(M{r}=\'Month Detail\'!$C$4,'
             f'COUNTIF($M${FIRST_ROW}:M{r},\'Month Detail\'!$C$4),""))'),
    }


def write_data(ws, records, styles, refreshed_label):
    """Replace Data rows. `styles` maps column -> dict(font, fill, fmt, align)."""
    # keep hand-set flags and notes
    keep = {}
    for r in range(FIRST_ROW, ws.max_row + 1):
        oid = ws.cell(r, 1).value
        if oid:
            keep[oid] = (ws.cell(r, 11).value, ws.cell(r, 12).value)
    for r in range(FIRST_ROW, max(ws.max_row, FIRST_ROW) + 1):
        for c in range(1, 17):
            ws.cell(r, c).value = None
    recs = sorted(records, key=lambda x: (x.get(F['held_date']) or "9999",
                                          x.get("CreatedDate") or ""))
    if len(recs) > LAST_ROW - FIRST_ROW + 1:
        sys.exit("Too many rows for the Data range.")
    for i, x in enumerate(recs):
        r = FIRST_ROW + i
        flag, note = keep.get(x["Id"], ("Y", None))
        if note is None and x["Id"] not in keep and x.get(F['held_date']) \
                and GHOST and x.get(F['loss_reason']) == GHOST:
            note = GHOST_NOTE
        vals = [x["Id"], x["Name"], x["StageName"], _dt(x.get("CreatedDate")),
                _dt(x.get(F['held_date'])), _d(x.get(F['first_meeting'])),
                x.get("Amount"), x.get(F['pipeline_source']), _d(x.get("CloseDate")),
                x.get(F['loss_reason']), flag or "Y", note]
        for c, v in enumerate(vals, start=1):
            ws.cell(r, c).value = v
        for c, f in formula_cells(r).items():
            ws.cell(r, c).value = f
        for c in range(1, 17):
            s = styles.get(c)
            if s:
                cell = ws.cell(r, c)
                cell.font, cell.fill, cell.number_format, cell.alignment, cell.border = \
                    s["font"], s["fill"], s["fmt"], s["align"], s["border"]
    ws["B2"] = refreshed_label
    return len(recs)


def styles_from_row(ws, r=FIRST_ROW):
    from copy import copy
    return {c: dict(font=copy(ws.cell(r, c).font), fill=copy(ws.cell(r, c).fill),
                    fmt=ws.cell(r, c).number_format, align=copy(ws.cell(r, c).alignment),
                    border=copy(ws.cell(r, c).border)) for c in range(1, 17)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--print-soql", action="store_true")
    ap.add_argument("--records")
    ap.add_argument("--workbook", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                       "commission-tracker.xlsx"))
    a = ap.parse_args()
    if a.print_soql or not a.records:
        print(SOQL)
        return
    from openpyxl import load_workbook
    recs = load_records(a.records)
    shutil.copy2(a.workbook, a.workbook.replace(".xlsx", ".backup.xlsx"))
    wb = load_workbook(a.workbook)          # formulas kept (never data_only)
    ws = wb["Data"]
    n = write_data(ws, recs, styles_from_row(ws),
                   datetime.now(ET).strftime("%Y-%m-%d %-I:%M %p ET"))
    wb.save(a.workbook)
    office = os.environ.get("XLSX_RECALC_BIN", "")
    if office and os.path.exists(office):
        res = subprocess.run([office, "xlsx", "recalc", a.workbook, "--json"],
                             capture_output=True, text=True)
        print(res.stdout.strip())
    print(f"Wrote {n} Salesforce rows to Data and recalculated {a.workbook}")


if __name__ == "__main__":
    main()
