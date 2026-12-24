"""Inspect the S1 Dataset workbook structure: sheets, headers, sample rows."""
import openpyxl

import sys
path = sys.argv[1] if len(sys.argv) > 1 else 'S1_dataset.xlsx'
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
print('Sheets:', wb.sheetnames)
for name in wb.sheetnames:
    ws = wb[name]
    print(f'\n=== {name} (dims={ws.calculate_dimension()}, max_row={ws.max_row}, max_col={ws.max_column}) ===')
    rows = []
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        rows.append(row)
        if i >= 6:
            break
    for r in rows:
        print(' | '.join(str(c)[:40] if c is not None else '-' for c in r[:12]))
