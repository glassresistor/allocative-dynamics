"""Dump the Description sheet fully + preview delay/galactose-only sheets;
extract methods text from paper.html around key terms."""
import re
import openpyxl

wb = openpyxl.load_workbook('S1_dataset.xlsx', read_only=True, data_only=True)
print('===== DESCRIPTION SHEET (all rows) =====')
for row in wb['Description'].iter_rows(values_only=True):
    cells = [str(c).strip() for c in row if c is not None and str(c).strip()]
    if cells:
        print(' | '.join(cells))

for name in ['0h_6hDelay', '3h_6hDelay', 'Galactose only run']:
    ws = wb[name]
    print(f'\n===== {name} (max_row={ws.max_row}, max_col={ws.max_column}) first 8 rows =====')
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        if i >= 8:
            break
        cells = [str(c)[:25] if c is not None else '-' for c in row[:14]]
        print(' | '.join(cells))

print('\n===== METHODS EXTRACT FROM paper.html =====')
text = re.sub(r'<[^>]+>', ' ', open('paper.html', encoding='utf-8', errors='ignore').read())
text = re.sub(r'\s+', ' ', text)
for kw in ['depletion rate', 'galactose concentration', 'single-cell', 'Gal1', 'variability of', 'microfluidic', 'time course']:
    hits = [m.start() for m in re.finditer(re.escape(kw), text, flags=re.I)]
    print(f'\n--- "{kw}": {len(hits)} hits')
    for h in hits[:2]:
        print(text[max(0, h - 400):h + 600])
