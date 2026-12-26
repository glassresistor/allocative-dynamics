#!/usr/bin/env python3
"""Deep inspect of S1_dataset.xlsx: dump full column layout for time sheets + galactose-only."""
import openpyxl
wb = openpyxl.load_workbook('S1_dataset.xlsx', read_only=True, data_only=True)

def dump(name, max_rows=6):
    ws = wb[name]
    print(f"\n===== {name} =====")
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        if i >= max_rows: break
        cells = [(j, str(c)[:40]) for j, c in enumerate(row) if c is not None]
        print(f"row{i}: {cells[:12]}")

for s in ['0.5h_total', 'Galactose only run']:
    dump(s)
# count rows per sheet to gauge data volume
print("\nrow counts:")
for name in wb.sheetnames:
    ws = wb[name]
    n = sum(1 for _ in ws.iter_rows(values_only=True))
    print(f"  {name}: {n}")