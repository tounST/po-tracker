#!/usr/bin/env python3
"""Open an encrypted backup and write one CSV per table (Excel-friendly).

  python3 scripts/backup/open_backup.py <backup.json.gz.age> <private-key.txt> <out-dir>

Needs the `age` program and the private key file toun keeps. CSVs are UTF-8
with a BOM so Excel shows Thai correctly. Also writes restore.sql, which puts
back ONLY rows that are missing (on conflict do nothing): it never overwrites or
deletes a row that exists. Running it is a separate step — see docs/BACKUP.md.
"""
import csv, gzip, json, os, subprocess, sys

# parents before children, so foreign keys hold
RESTORE_ORDER = ['users', 'role_permissions', 'config', 'po_list', 'po_items', 'stock_items',
                 'stock_movements', 'activity_log', 'client_errors']

if len(sys.argv) != 4:
    sys.exit(__doc__)
src, key, out = sys.argv[1:]
plain = subprocess.run(['age', '--decrypt', '-i', key, src], capture_output=True, check=True).stdout
doc = json.loads(gzip.decompress(plain))
os.makedirs(out, exist_ok=True)
for table, rows in doc['tables'].items():
    cols = sorted({k for r in rows for k in r}) if rows else []
    with open(os.path.join(out, f'{table}.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([json.dumps(r.get(c), ensure_ascii=False) if isinstance(r.get(c), (dict, list)) else r.get(c) for c in cols])
with open(os.path.join(out, 'backup.json'), 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
missing = set(doc['tables']) - set(RESTORE_ORDER)
if missing:
    sys.exit(f'RESTORE_ORDER in open_backup.py does not know: {sorted(missing)}')
with open(os.path.join(out, 'restore.sql'), 'w', encoding='utf-8') as f:
    f.write(f"-- restore missing rows from the backup of {doc['created_at']}\nbegin;\n")
    for t in RESTORE_ORDER:
        rows = doc['tables'].get(t) or []
        if not rows:
            continue
        body = json.dumps(rows, ensure_ascii=False)
        assert '$bk$' not in body
        identity = ' overriding system value' if t == 'client_errors' else ''
        f.write(f'insert into public.{t}{identity} select * from jsonb_populate_recordset(null::public.{t}, $bk${body}$bk$::jsonb) on conflict do nothing;\n')
    # restored ids must not be handed out again by the identity counter
    f.write("select setval(pg_get_serial_sequence('public.client_errors','id'), greatest((select coalesce(max(id),0) from public.client_errors), nextval(pg_get_serial_sequence('public.client_errors','id'))));\n")
    f.write('commit;\n')
print(f"backup from {doc['created_at']}:")
for t, n in doc['counts'].items():
    print(f'  {t}: {n}')
