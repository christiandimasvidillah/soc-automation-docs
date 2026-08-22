#!/usr/bin/env python3
from pathlib import Path
import argparse,json
a=argparse.ArgumentParser();a.add_argument('--runtime');a.add_argument('--tui');a.add_argument('--full-installer');a.add_argument('--manager-tag');q=a.parse_args();p=Path('site-config.json');c=json.loads(p.read_text())
if q.runtime:c['runtime_version']=q.runtime
if q.tui:c['manager_tui_version']=q.tui
if q.full_installer:c['latest_full_installer']=q.full_installer
if q.manager_tag:c['latest_manager_release']=q.manager_tag
p.write_text(json.dumps(c,indent=2)+'\n');print(json.dumps(c,indent=2))
