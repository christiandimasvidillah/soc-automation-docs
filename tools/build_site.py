#!/usr/bin/env python3
"""Static site generator for SOC Automation Platform Documentation (visual-upgrade-v3)."""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import shutil
from pathlib import Path
from typing import Any

import markdown

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
ASSETS_DIR = ROOT / "assets"
SITE_DIR = ROOT / "site"
CONFIG_PATH = ROOT / "site-config.json"

THEME_NAME = "visual-upgrade-v3-antigravity"

NAV_GROUPS: list[tuple[str, str, list[str]]] = [
 ("Mulai", "Start Here", ["index", "overview", "architecture", "installation"]),
 ("Operasional", "Core Operations", ["operations", "tui-reference", "notifications-viewers", "runbooks"]),
 ("AI & Playbook", "AI & Playbooks", ["feature-ai", "autofp", "jira-siem", "privacy-ai", "privacy"]),
 ("Keamanan & Tata Kelola", "Security & Governance", ["security", "configuration", "validation", "maintenance"]),
 ("Siklus Rilis & Dukungan", "Lifecycle & Support", ["update-backup-rollback", "diagnostics", "troubleshooting", "known-issues", "version-history"]),
]


def parse_markdown_doc(raw: str, fallback_slug: str) -> tuple[str, str, str]:
 text = raw.lstrip("\ufeff")
 fm_title = ""
 if text.startswith("---\n"):
     end = text.find("\n---\n", 4)
     if end != -1:
         fm = text[4:end]
         text = text[end + 5 :].lstrip("\n")
         m = re.search(r"^title:\s*(.+)$", fm, flags=re.MULTILINE)
         if m:
             fm_title = m.group(1).strip().strip('"').strip("'")
 h1 = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
 title = fm_title or (h1.group(1).strip() if h1 else fallback_slug.replace("-", " ").title())
 plain = re.sub(r"```.*?```", " ", text, flags=re.S)
 plain = re.sub(r"[#*`>\[\]()_|~-]", " ", plain)
 plain = re.sub(r"\s+", " ", plain).strip()
 excerpt = (plain[:170] + "...") if len(plain) > 170 else plain
 return title, text, excerpt


def flatten_toc(tokens: list[dict[str, Any]]) -> list[tuple[int, str, str]]:
 items: list[tuple[int, str, str]] = []

 def walk(nodes: list[dict[str, Any]]) -> None:
     for node in nodes:
         lvl = int(node.get("level", 2))
         if lvl in (2, 3):
             items.append((lvl, str(node.get("id", "")), str(node.get("name", ""))))
         walk(node.get("children") or [])

 walk(tokens)
 return items


def render_cmdk_modal() -> str:
 return """
<div id="cmdk-backdrop" class="cmdk-backdrop" role="dialog" aria-modal="true" aria-label="Quick Search">
  <div class="cmdk-modal">
 <div class="cmdk-input-row">
   <span class="mono" style="color:var(--cyan);font-size:0.9rem;">&gt;_</span>
   <input id="cmdk-input" class="cmdk-input" type="search" placeholder="Search docs, CLI commands, architecture, troubleshooting..." autocomplete="off">
   <span class="kbd">ESC</span>
 </div>
 <div id="cmdk-results" class="cmdk-results"></div>
 <div class="cmdk-foot">
   <span>↑↓ navigate · ↵ open</span>
   <span>SOC Automation Quick Palette</span>
 </div>
  </div>
</div>"""


def render_topbar(cfg: dict[str, Any], *, base: str, lang: str | None = None, slug: str | None = None) -> str:
 rv = html.escape(str(cfg.get("runtime_version", "1.0.8")))
 rel_url = html.escape(str(cfg.get("release_url", "#")))
 site_title = html.escape(str(cfg.get("site_title", "SOC Automation Platform")))
 is_doc = lang is not None and slug is not None

 if is_doc:
     id_href = f"../id/{slug}.html"
     en_href = f"../en/{slug}.html"
 else:
     id_href = "id/index.html"
     en_href = "en/index.html"

 mobile_btn = '<button id="mobile-menu-btn" class="mobile-menu-btn" type="button">Menu</button>' if is_doc else ""
 return f"""
<div id="scroll-progress" class="scroll-progress"></div>
<header class="topbar">
  <div style="display:flex;align-items:center;gap:10px;">
 {mobile_btn}
 <a class="brand" href="{base}index.html">
   <span class="brand-mark">SO</span>
   <span>{site_title}</span>
 </a>
  </div>
  <nav class="nav-center" aria-label="Primary">
 <a class="nav-link{' active' if not is_doc else ''}" href="{base}index.html">Home</a>
 <a class="nav-link{' active' if is_doc and slug == 'overview' else ''}" href="{base}{lang or 'id'}/overview.html">Overview</a>
 <a class="nav-link{' active' if is_doc and slug == 'architecture' else ''}" href="{base}{lang or 'id'}/architecture.html">Architecture</a>
 <a class="nav-link{' active' if is_doc and slug == 'tui-reference' else ''}" href="{base}{lang or 'id'}/tui-reference.html">TUI &amp; CLI</a>
 <a class="nav-link" href="{rel_url}" target="_blank" rel="noopener">Releases</a>
  </nav>
  <div class="nav-actions">
 <button class="search-trigger" type="button" data-open-cmdk>
   <span>Search</span>
   <span class="kbd">Ctrl K</span>
 </button>
 <div class="lang-pill" aria-label="Language">
   <a href="{id_href}" class="{'active' if lang == 'id' else ''}">ID</a>
   <a href="{en_href}" class="{'active' if lang == 'en' else ''}">EN</a>
 </div>
 <a class="version-pill" href="{rel_url}" target="_blank" rel="noopener">
   <span class="dot-live"></span>
   <span>v{rv}</span>
 </a>
  </div>
</header>"""


def render_landing(cfg: dict[str, Any]) -> str:
 title = html.escape(str(cfg.get("site_title", "SOC Automation Platform")))
 desc = html.escape(str(cfg.get("site_description", "")))
 owner = html.escape(str(cfg.get("owner", "Dimas Vidillah Christian")))
 rv = html.escape(str(cfg.get("runtime_version", "1.0.8")))
 tv = html.escape(str(cfg.get("manager_tui_version", rv)))
 full_inst = html.escape(str(cfg.get("latest_full_installer", f"v{rv}")))
 edition = html.escape(str(cfg.get("edition", "Gemini · Antigravity Edition")))
 channel = html.escape(str(cfg.get("channel", "stable")))
 rel_url = html.escape(str(cfg.get("release_url", "#")))
 repo_url = html.escape(str(cfg.get("repository_url", "#")))

 topbar = render_topbar(cfg, base="", lang=None, slug=None)
 return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — v{rv} ({edition})</title>
  <meta name="description" content="{desc}">
  <link rel="stylesheet" href="assets/docs.css">
</head>
<body data-base="">
{topbar}

<main>
  <section class="container hero">
 <div>
   <div class="eyebrow">
     <span class="dot-live"></span>
     <span>v{rv} · Epoch {cfg.get('epoch', 2)} · {edition}</span>
   </div>
   <h1>Autonomous SOC Precision.<br>Zero Standing Raw.</h1>
   <p class="hero-sub">
     Privacy-first Security Operations automation engineered for Jira, SIEM, Local AI, Gemini, and deterministic Blue/Green runtime control. Designed, built, and maintained by <strong>{owner}</strong>.
   </p>
   <div class="hero-cta">
     <a class="btn btn-primary" href="{rel_url}" target="_blank" rel="noopener">Download {full_inst} Installer</a>
     <a class="btn btn-ghost" href="id/index.html">Dokumentasi (ID)</a>
     <a class="btn btn-ghost" href="en/index.html">Docs (EN)</a>
     <button class="btn btn-ghost" type="button" data-open-cmdk>Quick Search <span class="kbd">Ctrl K</span></button>
   </div>
   <div class="spec-strip">
     <div class="spec-item"><span class="spec-val">v{rv}</span><span class="spec-lbl">Runtime &amp; TUI</span></div>
     <div class="spec-item"><span class="spec-val">0s Lease</span><span class="spec-lbl">Zone A Vault</span></div>
     <div class="spec-item"><span class="spec-val">4 Units</span><span class="spec-lbl">Systemd Stack</span></div>
     <div class="spec-item"><span class="spec-val">Read-Only</span><span class="spec-lbl">SIEM Console</span></div>
   </div>
 </div>

 <div class="stage-3d" aria-label="Interactive 3D Antigravity Core Visualization">
   <canvas id="antigravity-canvas"></canvas>
   <div class="hud-overlay">
     <div class="hud-row">
       <span class="hud-chip ok">STACK <strong>4/4 ACTIVE</strong></span>
       <span class="hud-chip">SLOT <strong>BLUE/GREEN</strong></span>
     </div>
     <div class="hud-row">
       <span class="hud-chip">DRAG / HOVER TO ORBIT</span>
       <span class="hud-chip">VAULT <strong>0600 · ZERO-RAW</strong></span>
     </div>
   </div>
 </div>
  </section>

  <section class="section container" data-reveal>
 <div class="section-head">
   <span class="section-tag">01 / Modular Platform Specs</span>
   <h2>Engineered like industrial hardware. Operated at keyboard speed.</h2>
   <p>Every subsystem isolates secrets, avoids uncontrolled mutations, and exposes deterministic state across CLI, 7-Hub TUI, Windows System Tray, and local Web SIEM Console.</p>
 </div>

 <div class="bento-grid">
   <article class="bento-card span-6">
     <span class="card-kicker">Unified Stack Control · v{rv}</span>
     <h3>Single-Pane Systemd --user Lifecycle</h3>
     <p>Control <code>soc-master</code>, <code>soc-viewer</code>, <code>soc-playbook-miner</code>, and <code>soc-human-disposition-reconcile</code> from one CLI (<code>socctl.py stack</code>) or TUI Hub 2—including 1-click <strong>Off-Shift Shutdown</strong> that drains workers and disables auto-start cleanly.</p>
     <div class="metric-row">
       <span class="tag-mono">socctl stack status</span>
       <span class="tag-mono">Off-Shift Mode</span>
       <span class="tag-mono">Linger + Keep-Alive PID</span>
     </div>
   </article>

   <article class="bento-card span-6">
     <span class="card-kicker">Zero-Standing-Raw Privacy Vault</span>
     <h3>Strict Zone A / Zone B Isolation</h3>
     <p>Raw SIEM alerts never persist at rest. Zone A leases expire in <code>0</code> seconds after deterministic sanitization, while Zone B stores only redacted operational artifacts locked at POSIX <code>0600</code>.</p>
     <div class="metric-row">
       <span class="tag-mono">0-byte raw persistence</span>
       <span class="tag-mono">0600 atomic .env</span>
       <span class="tag-mono">IP/Secret redaction</span>
     </div>
   </article>

   <article class="bento-card">
     <span class="card-kicker">Non-AI Deterministic Miner</span>
     <h3>5-Layer 0-TP Adversarial Gate</h3>
     <p>Mines candidate False Positive playbooks directly from sanitized Zone B history and routes approvals to Telegram inline buttons with fail-closed approver IDs and SHA-256 anti-replay nonces.</p>
   </article>

   <article class="bento-card">
     <span class="card-kicker">Web SIEM Console</span>
     <h3>127.0.0.1:8765 Strictly Read-Only</h3>
     <p>Full-viewport obsidian telemetry console with KQL/time bar, SVG analytics, Right Flyout Inspector, and guaranteed zero writes to <code>SOC_ROOT</code>.</p>
   </article>

   <article class="bento-card">
     <span class="card-kicker">Windows Native Tray</span>
     <h3>Hardened WSL2 Keep-Alive</h3>
     <p>Lightweight system tray controller keeps background WSL2 workers alive when closing terminal windows, with default-distro fallback, <code>tray.log</code> diagnostics, and Off-Shift exit.</p>
   </article>
 </div>
  </section>

  <section class="section container" data-reveal>
 <div class="section-head">
   <span class="section-tag">02 / Interactive Operations Preview</span>
   <h2>Inspect the runtime telemetry before you deploy.</h2>
   <p>Switch between live operational views to see how Unified Stack Control, Blue/Green cutover, and the Non-AI Playbook Miner behave in production.</p>
 </div>

 <div class="showcase">
   <div class="showcase-tabs" role="tablist">
     <button class="showcase-tab active" type="button" data-panel="panel-stack">
       <strong>Unified Stack Control</strong>
       <span>socctl.py stack status</span>
     </button>
     <button class="showcase-tab" type="button" data-panel="panel-deploy">
       <strong>Atomic Blue/Green Deploy</strong>
       <span>Zero-downtime release cutover</span>
     </button>
     <button class="showcase-tab" type="button" data-panel="panel-privacy">
       <strong>Zero-Standing-Raw Vault</strong>
       <span>Zone A 0s lease &rarr; Zone B 0600</span>
     </button>
     <button class="showcase-tab" type="button" data-panel="panel-miner">
       <strong>Playbook Miner + Telegram</strong>
       <span>5-layer 0-TP approval gate</span>
     </button>
   </div>

   <div class="terminal-box">
     <div class="terminal-bar">
       <span class="dots"><i></i><i></i><i></i></span>
       <span>soc@wsl2:~/SOC-Automation — v{rv}</span>
     </div>
     <pre id="panel-stack" class="terminal-panel active">$ socctl.py --root ~/SOC-Automation stack status

SOC Automation — Unified Stack Control Status
==========================================================================
Systemd User    : AVAILABLE | Linger=yes
WSL Keep-Alive  : ACTIVE (PID=31849)
Core Stack      : 4/4 active | Auto-Start=ALL_ENABLED
Runtime Slot    : active_slot=blue | master_alive=True | worker_alive=True
Web Console     : LISTENING (http://127.0.0.1:8765)

ALIAS      ROLE      ACTIVE      AUTO-START   UNIT
--------------------------------------------------------------------------
master     core      ACTIVE      ENABLED      soc-master.service
viewer     core      ACTIVE      ENABLED      soc-viewer.service
miner      core      ACTIVE      ENABLED      soc-playbook-miner.service
reconcile  core      ACTIVE      ENABLED      soc-human-disposition-reconcile.service</pre>
     <pre id="panel-deploy" class="terminal-panel">$ socctl.py --root ~/SOC-Automation deploy --package soc-automation-patch-v{rv}.zip

[1/4] Verifying SHA-256 manifest &amp; Epoch 2 SemVer contract ... PASS
[2/4] Snapshot backup created (mode 0600) .................... PASS
[3/4] Spawning standby worker &amp; running health preflight ..... HEALTHY
[4/4] Atomic slot cutover &amp; graceful active worker drain ..... COMMITTED

Deployment committed: 1.0.8 -&gt; {rv} (mode=online, auto_rollback=armed)</pre>
     <pre id="panel-privacy" class="terminal-panel">$ Privacy Pipeline Enforcement (Zone A -&gt; Zone B)

[INGEST]   SIEM alert payload fetched in memory (Zone A lease = 0s)
[REDACT]   Hostnames, internal IPs, tokens, and user secrets scrubbed
[PERSIST]  Sanitized Zone B JSON written atomically (chmod 0600)
[VERIFY]   Raw standing files on disk: 0 bytes | Console writes: 0 bytes</pre>
     <pre id="panel-miner" class="terminal-panel">$ socctl.py --root ~/SOC-Automation playbook approval-status

mode               : NON_AI_DETERMINISTIC (PLAYBOOK_MINER_AI_ASSIST=false)
adversarial_gate   : 5-LAYER 0-TP ENFORCED
telegram_poller    : SINGLE_LOCKED (flock) + SHA-256 anti-replay
pending_candidates : Routed to TELEGRAM_TOPIC_AUTO_CLOSE with inline buttons</pre>
   </div>
 </div>
  </section>

  <section class="section container" data-reveal>
 <div class="section-head">
   <span class="section-tag">03 / Architecture Dataflow</span>
   <h2>Clear boundaries from alert ingestion to controlled action.</h2>
   <p>Every transition between Jira, SIEM, sanitization, AI reasoning, and local observability is auditable and reversible.</p>
 </div>

 <div class="arch-card">
   <svg class="arch-svg" viewBox="0 0 980 230" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="SOC Automation Architecture Pipeline">
     <defs>
       <linearGradient id="gCyan" x1="0" y1="0" x2="1" y2="1">
         <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.28"/>
         <stop offset="100%" stop-color="#6366f1" stop-opacity="0.16"/>
       </linearGradient>
       <linearGradient id="gGreen" x1="0" y1="0" x2="1" y2="1">
         <stop offset="0%" stop-color="#10b981" stop-opacity="0.26"/>
         <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.12"/>
       </linearGradient>
     </defs>
     <path class="flow-line" d="M185 115 H255 M435 115 H505 M685 115 H755" stroke="#38bdf8" stroke-width="2"/>
     <rect x="20" y="65" width="165" height="100" rx="14" fill="url(#gCyan)" stroke="rgba(56,189,248,0.45)"/>
     <text x="102" y="106" text-anchor="middle" fill="#ffffff" font-family="Inter,sans-serif" font-size="14" font-weight="700">Jira &amp; SIEM</text>
     <text x="102" y="128" text-anchor="middle" fill="#94a3b8" font-family="monospace" font-size="11">Read-Only Intake</text>

     <rect x="255" y="65" width="180" height="100" rx="14" fill="url(#gGreen)" stroke="rgba(16,185,129,0.48)"/>
     <text x="345" y="106" text-anchor="middle" fill="#ffffff" font-family="Inter,sans-serif" font-size="14" font-weight="700">Privacy Vault</text>
     <text x="345" y="128" text-anchor="middle" fill="#6ee7b7" font-family="monospace" font-size="11">Zone A (0s) → Zone B</text>

     <rect x="505" y="65" width="180" height="100" rx="14" fill="url(#gCyan)" stroke="rgba(129,140,248,0.52)"/>
     <text x="595" y="106" text-anchor="middle" fill="#ffffff" font-family="Inter,sans-serif" font-size="14" font-weight="700">Decision Engine</text>
     <text x="595" y="128" text-anchor="middle" fill="#c7d2fe" font-family="monospace" font-size="11">Playbooks + AI / 0-TP</text>

     <rect x="755" y="45" width="205" height="60" rx="12" fill="rgba(13,19,33,0.9)" stroke="rgba(56,189,248,0.4)"/>
     <text x="857" y="73" text-anchor="middle" fill="#ffffff" font-family="Inter,sans-serif" font-size="13" font-weight="700">Controlled Actions</text>
     <text x="857" y="91" text-anchor="middle" fill="#94a3b8" font-family="monospace" font-size="10">SHADOW / APPROVAL / ACTIVE</text>

     <rect x="755" y="125" width="205" height="60" rx="12" fill="rgba(13,19,33,0.9)" stroke="rgba(16,185,129,0.4)"/>
     <text x="857" y="153" text-anchor="middle" fill="#ffffff" font-family="Inter,sans-serif" font-size="13" font-weight="700">Observability &amp; Tray</text>
     <text x="857" y="171" text-anchor="middle" fill="#6ee7b7" font-family="monospace" font-size="10">Web Console · TUI · Telegram</text>
   </svg>
 </div>
  </section>

  <section class="section container" data-reveal>
 <div class="release-sheet">
   <div>
     <span class="section-tag">04 / Verified Release Package</span>
     <h2 style="margin:0 0 12px;font-size:clamp(1.6rem,2.8vw,2.2rem);letter-spacing:-0.03em;">Ready for clean install or atomic upgrade.</h2>
     <p style="margin:0 0 24px;color:var(--text-muted);">Every release package ships with SHA-256 verification manifests, automated pre-deploy backup, and full bilingual documentation in Indonesian and English.</p>
     <div class="hero-cta" style="margin-bottom:0;">
       <a class="btn btn-primary" href="{rel_url}" target="_blank" rel="noopener">Open GitHub Releases ({full_inst})</a>
       <a class="btn btn-ghost" href="id/installation.html">Panduan Instalasi</a>
       <a class="btn btn-ghost" href="en/installation.html">Install Guide</a>
     </div>
   </div>
   <div>
     <table class="spec-table">
       <tr><td>Full Installer</td><td>{full_inst}</td></tr>
       <tr><td>Runtime</td><td>v{rv}</td></tr>
       <tr><td>Manager / TUI</td><td>v{tv}</td></tr>
       <tr><td>Channel</td><td>{channel}</td></tr>
       <tr><td>Full Installer Gate</td><td class="badge-pass">{html.escape(str(cfg.get('full_installer_acceptance', 'PASS')))}</td></tr>
       <tr><td>Custom Root Gate</td><td class="badge-pass">{html.escape(str(cfg.get('custom_root_acceptance', 'PASS')))}</td></tr>
     </table>
   </div>
 </div>
  </section>
</main>

<footer class="footer">
  <div class="container footer-inner">
 <span>&copy; 2026 {owner} · {title} v{rv} ({edition})</span>
 <div style="display:flex;gap:16px;">
   <a href="id/index.html">Docs ID</a>
   <a href="en/index.html">Docs EN</a>
   <a href="{rel_url}" target="_blank" rel="noopener">Releases</a>
   <a href="{repo_url}" target="_blank" rel="noopener">Repository</a>
 </div>
  </div>
</footer>

{render_cmdk_modal()}
<script src="assets/docs.js" defer></script>
</body>
</html>
"""


def render_doc_page(
 cfg: dict[str, Any],
 *,
 lang: str,
 slug: str,
 title: str,
 body_html: str,
 toc_items: list[tuple[int, str, str]],
 ordered_pages: list[tuple[str, str]],
 titles_map: dict[str, str],
) -> str:
 site_title = html.escape(str(cfg.get("site_title", "SOC Automation Platform")))
 owner = html.escape(str(cfg.get("owner", "Dimas Vidillah Christian")))
 rv = html.escape(str(cfg.get("runtime_version", "1.0.8")))
 topbar = render_topbar(cfg, base="../", lang=lang, slug=slug)

 # Sidebar grouped navigation
 grouped_slugs: set[str] = set()
 sidebar_parts: list[str] = []
 for lbl_id, lbl_en, slugs in NAV_GROUPS:
     present = [s for s in slugs if s in titles_map]
     if not present:
         continue
     grouped_slugs.update(present)
     glabel = lbl_id if lang == "id" else lbl_en
     links = "\n".join(
         f'      <a class="side-link{" active" if s == slug else ""}" href="{s}.html">{html.escape(titles_map[s])}</a>'
         for s in present
     )
     sidebar_parts.append(f'    <div class="nav-group">\n      <div class="nav-group-title">{html.escape(glabel)}</div>\n{links}\n    </div>')

 extras = [s for s in sorted(titles_map) if s not in grouped_slugs]
 if extras:
     links = "\n".join(
         f'      <a class="side-link{" active" if s == slug else ""}" href="{s}.html">{html.escape(titles_map[s])}</a>'
         for s in extras
     )
     sidebar_parts.append(f'    <div class="nav-group">\n      <div class="nav-group-title">{"Lainnya" if lang == "id" else "More"}</div>\n{links}\n    </div>')
 sidebar_html = "\n".join(sidebar_parts)

 # Prev / Next pager
 idx = next((i for i, (s, _) in enumerate(ordered_pages) if s == slug), -1)
 prev_html = "<div></div>"
 next_html = "<div></div>"
 if idx > 0:
     ps, pt = ordered_pages[idx - 1]
     prev_html = f'<a class="pager-card" href="{ps}.html"><span class="pager-dir">&larr; {"Sebelumnya" if lang == "id" else "Previous"}</span><span class="pager-title">{html.escape(pt)}</span></a>'
 if 0 <= idx < len(ordered_pages) - 1:
     ns, nt = ordered_pages[idx + 1]
     next_html = f'<a class="pager-card next" href="{ns}.html"><span class="pager-dir">{"Berikutnya" if lang == "id" else "Next"} &rarr;</span><span class="pager-title">{html.escape(nt)}</span></a>'

 # Right ToC rail
 if toc_items:
     toc_links = "\n".join(
         f'    <a class="toc-link lvl-{lvl}" href="#{html.escape(hid)}">{html.escape(name)}</a>'
         for lvl, hid, name in toc_items
     )
 else:
     toc_links = f'    <span style="font-size:0.78rem;color:var(--text-dim);">{"Ringkasan halaman" if lang == "id" else "Page overview"}</span>'

 return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} — {site_title} v{rv}</title>
  <link rel="stylesheet" href="../assets/docs.css">
</head>
<body data-base="../">
{topbar}

<div class="docs-shell">
  <aside id="docs-sidebar" class="sidebar" aria-label="Documentation Navigation">
{sidebar_html}
  </aside>

  <main class="doc-main">
 <div class="doc-crumb">
   <a href="../index.html">Home</a>
   <span>/</span>
   <a href="index.html">Docs ({lang.upper()})</a>
   <span>/</span>
   <span>{html.escape(slug)}</span>
 </div>
 <article class="doc-article">
   {body_html}
 </article>
 <nav class="doc-pager" aria-label="Pagination">
   {prev_html}
   {next_html}
 </nav>
 <footer class="footer" style="margin-top:44px;padding:22px 0 0;">
   <div class="footer-inner">
     <span>{site_title} v{rv} · {owner}</span>
     <a href="../{'en' if lang == 'id' else 'id'}/{slug}.html">Switch to {'English' if lang == 'id' else 'Bahasa Indonesia'}</a>
   </div>
 </footer>
  </main>

  <aside class="toc-rail" aria-label="On this page">
 <div class="toc-title">{"Di Halaman Ini" if lang == "id" else "On This Page"}</div>
{toc_links}
  </aside>
</div>

{render_cmdk_modal()}
<script src="../assets/docs.js" defer></script>
</body>
</html>
"""


def main() -> int:
 cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
 if SITE_DIR.exists():
     shutil.rmtree(SITE_DIR)
 (SITE_DIR / "assets").mkdir(parents=True, exist_ok=True)
 (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

 for asset in ASSETS_DIR.glob("*"):
     if asset.is_file():
         shutil.copy2(asset, SITE_DIR / "assets" / asset.name)

 (SITE_DIR / "index.html").write_text(render_landing(cfg), encoding="utf-8")

 search_index: list[dict[str, str]] = []
 total_pages = 0

 for lang in ("id", "en"):
     lang_src = DOCS_DIR / lang
     lang_out = SITE_DIR / lang
     lang_out.mkdir(parents=True, exist_ok=True)

     parsed: dict[str, tuple[str, str, str]] = {}
     for md_file in sorted(lang_src.glob("*.md")):
         slug = md_file.stem
         parsed[slug] = parse_markdown_doc(md_file.read_text(encoding="utf-8", errors="replace"), slug)

     titles_map = {slug: info[0] for slug, info in parsed.items()}
     ordered_slugs: list[str] = []
     for _, _, slugs in NAV_GROUPS:
         for s in slugs:
             if s in parsed and s not in ordered_slugs:
                 ordered_slugs.append(s)
     for s in sorted(parsed):
         if s not in ordered_slugs:
             ordered_slugs.append(s)
     ordered_pages = [(s, titles_map[s]) for s in ordered_slugs]

     for slug in ordered_slugs:
         title, md_body, excerpt = parsed[slug]
         md = markdown.Markdown(extensions=["fenced_code", "tables", "toc", "sane_lists"])
         body_html = md.convert(md_body)
         toc_items = flatten_toc(getattr(md, "toc_tokens", []))
         page_html = render_doc_page(
             cfg,
             lang=lang,
             slug=slug,
             title=title,
             body_html=body_html,
             toc_items=toc_items,
             ordered_pages=ordered_pages,
             titles_map=titles_map,
         )
         (lang_out / f"{slug}.html").write_text(page_html, encoding="utf-8")
         total_pages += 1
         search_index.append(
             {
                 "lang": lang,
                 "slug": slug,
                 "title": title,
                 "url": f"{lang}/{slug}.html",
                 "excerpt": excerpt,
                 "content": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_html))[:900],
             }
         )

 (SITE_DIR / "assets" / "search-index.json").write_text(
     json.dumps(search_index, ensure_ascii=False, indent=2) + "\n",
     encoding="utf-8",
 )

 metadata = {
     **cfg,
     "theme": THEME_NAME,
     "pages": total_pages,
     "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
 }
 (SITE_DIR / "site-metadata.json").write_text(
     json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
     encoding="utf-8",
 )

 print(json.dumps({"status": "PASS", "pages": total_pages, "theme": THEME_NAME}, indent=2))
 return 0


if __name__ == "__main__":
 raise SystemExit(main())
