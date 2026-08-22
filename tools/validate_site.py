#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
r=Path('.').resolve();i={p.stem for p in (r/'docs/id').glob('*.md')};e={p.stem for p in (r/'docs/en').glob('*.md')};x=[]
if i!=e:x.append('ID/EN parity mismatch')
for p in r.rglob('*'):
 if p.is_file() and (p.name=='.env' or p.suffix.lower() in {'.key','.pem','.p12','.pfx','.sqlite','.sqlite3','.db','.jsonl'}):x.append('prohibited file: '+str(p.relative_to(r)))
pat=re.compile(r'\b(jika|untuk|yang|tidak|dengan|setelah|sebelum|gunakan|periksa|pastikan|halaman|tiket|berhasil|gagal)\b',re.I)
for p in (r/'docs/en').glob('*.md'):
 if pat.search(p.read_text()):x.append('possible untranslated text: '+p.name)
print(json.dumps({'status':'FAIL' if x else 'PASS','errors':x,'pages_per_language':len(i)},indent=2));sys.exit(bool(x))
