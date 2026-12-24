"""Scan time-point sheets for block structure: find header rows (text blocks) and
numeric regions, so we can locate per-cell YFP trajectories / induction data."""
import openpyxl

wb = openpyxl.load_workbook('S1_dataset.xlsx', read_only=True, data_only=True)

def resolve(name):
    for n in wb.sheetnames:
        if n.strip().lower() == name.strip().lower():
            return n
    raise KeyError(f'no sheet matching {name!r}; have {wb.sheetnames}')

def scan(name):
    ws = wb[resolve(name)]
    print(f'\n########## {name}  (rows={ws.max_row}, cols={ws.max_column}) ##########')
    rows = list(ws.iter_rows(values_only=True))
    # classify each row: all-numeric / has-text-header / empty
    for i, row in enumerate(rows):
        vals = [v for v in row if v is not None]
        if not vals:
            continue
        texts = [str(v) for v in vals if isinstance(v, str)]
        nums = [v for v in vals if isinstance(v, (int, float))]
        if len(texts) >= 1 and len(nums) == 0:
            print(f'row {i:4d} TEXT-HEADER ({len(texts)}): ' + ' | '.join(t[:35] for t in texts[:8]))
        elif texts and nums:
            preview = ' | '.join(str(v)[:24] for v in vals[:6])
            print(f'row {i:4d} MIXED ({len(texts)}txt,{len(nums)}num): {preview}')
    # print first 40 rows raw-ish compactly
    print(f'--- first 40 rows (compact) ---')
    for i, row in enumerate(rows[:40]):
        cells = []
        for v in row[:10]:
            if v is None:
                continue
            s = str(v)
            cells.append(s[:28] if len(s) > 28 else s)
        print(f'{i:4d}: ' + ' | '.join(cells))

scan('8h total')
scan('0.25h_total')
