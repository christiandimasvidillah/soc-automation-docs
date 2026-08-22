#!/usr/bin/env python3
from pathlib import Path
import argparse,html,json,re,shutil
import markdown
NAV=[('index','Beranda','Home'),('overview','Ikhtisar','Overview'),('architecture','Arsitektur','Architecture'),('installation','Instalasi','Installation'),('configuration','Konfigurasi','Configuration'),('tui-reference','Referensi TUI','TUI Reference'),('feature-ai','Feature dan AI','Feature and AI'),('privacy-ai','Privacy dan AI','Privacy and AI'),('jira-siem','Jira dan SIEM','Jira and SIEM'),('autofp','Auto-FP','Auto-FP'),('notifications-viewers','Notifikasi dan Viewer','Notifications and Viewers'),('operations','Operasi Harian','Daily Operations'),('update-backup-rollback','Update dan Rollback','Update and Rollback'),('runbooks','Runbook','Runbooks'),('troubleshooting','Troubleshooting','Troubleshooting'),('security','Keamanan','Security'),('validation','Validasi','Validation'),('known-issues','Known Issues','Known Issues'),('version-history','Riwayat Versi','Version History')]
def parse(t):
 m={};body=t
 if t.startswith('---\n'):
  _,h,body=t.split('---\n',2)
  for x in h.splitlines():
   if ':' in x:k,v=x.split(':',1);m[k.strip()]=v.strip().strip('"')
 return m,body
def page(c,l,s,t,b):
 o='en' if l=='id' else 'id';ol='English' if l=='id' else 'Indonesia';home='Portofolio' if l=='id' else 'Portfolio Home';nav=''.join('<a href="%s.html">%s</a>'%(x,i if l=='id' else e) for x,i,e in NAV)
 return '<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><link rel="stylesheet" href="../assets/docs.css"></head><body><header><a class="brand" href="../index.html">%s</a><span class="badge">%s - Runtime v%s - TUI v%s</span><a href="../index.html">%s</a><a href="%s">Download</a><a href="../%s/%s.html">%s</a></header><div class="layout"><nav>%s</nav><main><h1>%s</h1>%s</main></div><footer>Designed, built, and maintained by %s</footer><script src="../assets/docs.js"></script></body></html>'%(l,html.escape(t),html.escape(c['site_title']),c['status'],c['runtime_version'],c['manager_tui_version'],home,c['release_url'],o,s,ol,nav,html.escape(t),b,html.escape(c['owner']))
def main():
 a=argparse.ArgumentParser();a.add_argument('--root',default='.');q=a.parse_args();r=Path(q.root).resolve();c=json.loads((r/'site-config.json').read_text());site=r/'site'
 if site.exists():shutil.rmtree(site)
 (site/'assets').mkdir(parents=True);shutil.copytree(r/'assets',site/'assets',dirs_exist_ok=True);idx=[]
 land='<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><link rel="stylesheet" href="assets/docs.css"></head><body><header><span class="brand">%s</span><span class="badge">%s - %s</span><a href="id/index.html">Indonesia</a><a href="en/index.html">English</a></header><main class="hero"><p>Cybersecurity Automation Portfolio</p><h1>%s</h1><p>Privacy-first Security Operations automation for Jira, SIEM, Local AI, Gemini, observability, controlled response, and secure release engineering.</p><p>Designed, built, and maintained by <strong>%s</strong></p><a class="btn" href="%s">Download Full Installer</a><a class="btn alt" href="id/index.html">Buka Dokumentasi</a><h2>Current versions</h2><p>Runtime v%s - Manager/TUI v%s - %s</p></main></body></html>'%(c['site_title'],c['site_title'],c['status'],c['latest_full_installer'],c['site_title'],c['owner'],c['release_url'],c['runtime_version'],c['manager_tui_version'],c['channel'])
 (site/'index.html').write_text(land)
 for l in ('id','en'):
  (site/l).mkdir()
  for p in sorted((r/'docs'/l).glob('*.md')):
   m,md=parse(p.read_text());t=m.get('title',p.stem.replace('-',' ').title());b=markdown.markdown(md,extensions=['fenced_code','tables','toc']);(site/l/(p.stem+'.html')).write_text(page(c,l,p.stem,t,b));idx.append({'lang':l,'slug':p.stem,'title':t,'text':re.sub('<[^>]+>',' ',b)[:1400]})
 (site/'assets/search-index.json').write_text(json.dumps(idx,ensure_ascii=False));(site/'site-metadata.json').write_text(json.dumps(c,indent=2));(site/'robots.txt').write_text('User-agent: *\nAllow: /\n');print(json.dumps({'status':'PASS','pages':len(idx)},indent=2))
if __name__=='__main__':main()
