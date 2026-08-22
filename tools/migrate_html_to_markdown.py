#!/usr/bin/env python3
from pathlib import Path
import argparse
from bs4 import BeautifulSoup
a=argparse.ArgumentParser();a.add_argument('--root',default='.');q=a.parse_args();r=Path(q.root).resolve()
for l in ('id','en'):
 o=r/'docs'/l;o.mkdir(parents=True,exist_ok=True)
 for p in sorted((r/'site'/l).glob('*.html')):
  s=BeautifulSoup(p.read_text(),'html.parser');m=s.find('main') or s.find('article') or s.body;h=m.find('h1') if m else None;t=h.get_text(' ',strip=True) if h else p.stem.replace('-',' ').title()
  if h:h.extract()
  body='\n'.join(str(x) for x in m.contents).strip() if m else '';(o/(p.stem+'.md')).write_text('---\ntitle: "'+t.replace('"',"'")+'"\n---\n\n'+body+'\n')
print('PASS: migrated HTML pages into Markdown sources')
