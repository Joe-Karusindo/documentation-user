#!/usr/bin/env python3
"""Cari External ID yang mengandung spasi di folder modul + tip cek database."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
bad = []

# 1) XML: id="..." atau id='...'
xml_re = re.compile(r"""\bid\s*=\s*(['"])([^'"]*)\1""")
ref_re = re.compile(r"""\bref\s*\(\s*(['"])([^'"]*)\1\s*\)""")
groups_re = re.compile(r"""\bgroups\s*=\s*(['"])([^'"]*)\1""")

for path in ROOT.rglob('*'):
    if path.suffix.lower() not in {'.xml', '.csv'} or '__pycache__' in path.parts:
        continue
    text = path.read_text(encoding='utf-8', errors='replace')
    if path.suffix.lower() == '.xml':
        for m in xml_re.finditer(text):
            if ' ' in m.group(2):
                bad.append((path, f'xml id={m.group(2)!r}'))
        for m in ref_re.finditer(text):
            if ' ' in m.group(2):
                bad.append((path, f'ref({m.group(2)!r})'))
        for m in groups_re.finditer(text):
            # groups can be comma-separated xmlids
            for part in m.group(2).split(','):
                part = part.strip()
                if ' ' in part:
                    bad.append((path, f'groups={part!r}'))
    else:
        # CSV: kolom id (pertama) dan kolom *:id tidak boleh spasi
        with path.open(newline='', encoding='utf-8-sig') as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                continue
            for i, row in enumerate(reader, start=2):
                for key, val in row.items():
                    if val is None:
                        continue
                    key_l = (key or '').lower()
                    if key_l == 'id' or key_l.endswith(':id'):
                        if ' ' in val:
                            bad.append((path, f'line {i} {key}={val!r}'))

print('=== Hasil cek file ===')
if not bad:
    print('OK: tidak ada External ID ber-spasi di XML/CSV modul ini.')
    print()
    print('Kemungkinan besar data kotor di DATABASE. Jalankan SQL:')
    print("  SELECT id, module, name FROM ir_model_data")
    print("  WHERE name LIKE '% %' OR module LIKE '% %';")
    print()
    print('Khusus modul ini:')
    print("  SELECT id, module, name FROM ir_model_data")
    print("  WHERE module = 'ab_account_product' AND (name LIKE '% %' OR module LIKE '% %');")
    print()
    print('Hapus yang invalid (backup dulu), contoh:')
    print("  DELETE FROM ir_model_data WHERE name LIKE '% %' OR module LIKE '% %';")
else:
    print(f'DITEMUKAN {len(bad)} masalah:')
    for path, msg in bad:
        print(f'  - {path.relative_to(ROOT)}: {msg}')
    sys.exit(1)
