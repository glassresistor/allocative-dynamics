#!/usr/bin/env python3
"""Inspect 'Galactose only run' sheet layout beyond the description block."""
import openpyxl
wb = openpyxl.load_workbook('S1_dataset.xlsx', read_only=True, data_only=True)
ws = wb['Galactose only run']
for i, row in enumerate(ws.iter_rows(values_only=True)):
    if 5 <= i < 40 or (60 <= i < 75):
        cells = [(j, str(c)[:30]) for j, c in enumerate(row) if c is not None]
        print(f"row{i}: {cells[:10]}")
    if i > 80: break