#!/usr/bin/env python3
"""Inspect S1_dataset.xlsx structure for Study 10 (alpha-criticality probe)."""
import openpyxl
wb = openpyxl.load_workbook('S1_dataset.xlsx', read_only=True, data_only=True)
print("sheets:", wb.sheetnames)
for name in wb.sheetnames:
    ws = wb[name]
    rows = ws.iter_rows(values_only=True)
    header = next(rows, None)
    n = 0
    first_data = None
    for r in rows:
        n += 1
        if first_data is None and any(c is not None for c in r):
            first_data = r
        if n > 3 and first_data is not None:
            break
    print(f"\n== {name}: ~rows sampled, header={header}")
    print(f"   first data row: {first_data}")