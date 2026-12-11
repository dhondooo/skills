#!/usr/bin/env python3
"""
Render public/index.html from site/plugins.json. Standard library only.

    python3 site/build.py           # write public/index.html
    python3 site/build.py --check   # exit 1 if public/index.html is stale

The page is committed, so Cloudflare Pages serves `public/` with no build step.
Re-run this after editing plugins.json, and commit both.
"""

import argparse
import html
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "site", "plugins.json")
TARGET = os.path.join(ROOT, "public", "index.html")
CATALOGUE = "dhondooo-skills"

ICONS = {
    "flag": '<path d="M5 21V4" /><path d="M5 4h11l-2 4 2 4H5" fill="#fca5a5" />',
    "check": '<rect x="4" y="4" width="16" height="16" fill="#86efac" /><path d="M8 12.5l2.5 2.5L16 9" />',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.5 8-8 9-4.5-1-8-4.5-8-9V6z" fill="#93c5fd" /><path d="M9 12h6" />',
    "people": '<circle cx="9" cy="9" r="3" fill="#fde047" /><circle cx="16.5" cy="10" r="2.5" /><path d="M3.5 19c.8-3 3-4.5 5.5-4.5s4.7 1.5 5.5 4.5" /><path d="M15 15c2.3 0 4.3 1.3 5 4" />',
    "sync": '<path d="M4 12a8 8 0 0 1 13.7-5.6L20 9" /><path d="M20 4v5h-5" /><path d="M20 12a8 8 0 0 1-13.7 5.6L4 15" /><path d="M4 20v-5h5" />',
    "layers": '<path d="M12 3l9 5-9 5-9-5z" fill="#c4b5fd" /><path d="M3 13l9 5 9-5" /><path d="M3 17.5l9 5 9-5" />',
}

COPY_ICON = ('<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" />'
             '<path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1" /></svg>')

e = html.escape


def icon(name):
    return ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def command(text, label):
    return (f'<div class="cmd"><code>{e(text)}</code>'
            f'<button type="button" class="copy" data-copy="{e(text)}" aria-label="Copy: {e(label)}">'
            f'{COPY_ICON}<span>Copy</span></button></div>')


def card(p, n):
    marketplace = "dhondooo-" + p["name"] if p["name"] != "progressive-claude-md" else "progressive-claude-md"
    skills = "".join(f'<li><span class="skill-name">{e(n)}</span><span class="skill-sum">{e(s)}</span></li>'
                     for n, s in p["skills"])
    count = len(p["skills"])
    return f"""
      <article class="app-card" id="{e(p['name'])}" data-fig="fig. {n:02d}">
        <div class="card-head">
          <div class="card-identity">
            <span class="card-icon">{icon(p['icon'])}</span>
            <div class="card-titles">
              <div class="card-title-row">
                <h2 class="card-title">{e(p['name'])}</h2>
                <span class="card-version">{e(p['version'])}</span>
              </div>
              <span class="card-category">{e(p['category'])}</span>
            </div>
          </div>
        </div>
        <p class="card-tagline">{e(p['tagline'])}</p>
        <details class="skills">
          <summary>{count} skill{'s' if count != 1 else ''}</summary>
          <ul>{skills}</ul>
        </details>
        <div class="install">
          {command(f"/plugin marketplace add {p['repo']}", f"add the {p['name']} marketplace")}
          {command(f"/plugin install {p['name']}@{marketplace}", f"install {p['name']}")}
        </div>
        <div class="card-foot">
          <span class="card-tech">Claude Code and any SKILL.md agent</span>
          <nav class="card-links"><a href="https://github.com/{e(p['repo'])}">Source</a></nav>
        </div>
      </article>"""


def render(plugins):
    total = sum(len(p["skills"]) for p in plugins)
    cards = "".join(card(p, i + 1) for i, p in enumerate(plugins))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Skills | DHONDOOO</title>
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <meta name="description" content="Skills and plugins for Claude Code and other coding agents, each written from something actually hit and verified.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@600&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css?v=2">
  <script src="/mode.js?v=2"></script>
</head>
<body>
  <header class="masthead">
    <div class="masthead-inner">
      <div class="brand-cluster">
        <a href="/" class="brand-mark" aria-label="Dhondooo Skills home">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M15 4L9 20"/></svg>
        </a>
        <span class="brand-name">dhondooo.skills</span>
      </div>
      <nav class="masthead-links">
        <a href="https://apps.dhondooo.com">Apps</a>
        <a href="https://themes.dhondooo.com">Themes</a>
        <a href="https://github.com/dhondooo/skills">GitHub</a>
        <button id="mode" class="mode" type="button" aria-label="Switch to dark mode" aria-pressed="false">
          <svg class="i-moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
          <svg class="i-sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
        </button>
      </nav>
    </div>
  </header>

  <main class="page-container">
    <section class="editorial-hero">
      <p class="kicker">Skills / catalogue</p>
      <h1 class="hero-title">Skills Directory</h1>
      <p class="dim">{len(plugins)} plugins · {total} skills</p>
      <p class="hero-lead">
        Skills for Claude Code and other coding agents. Each one was written from
        something actually hit and verified, not from documentation.
      </p>
      <div class="install install-all panel" data-fig="fig. 00 — every plugin">
        <p class="install-label">Every plugin from one place</p>
        {command("/plugin marketplace add dhondooo/skills", "add the dhondooo skills catalogue")}
        {command(f"/plugin install landmines@{CATALOGUE}", "install landmines from the catalogue")}
      </div>
    </section>

    <div class="apps-grid" aria-label="Plugins">{cards}
    </div>
  </main>

  <footer class="colophon">
    <p>&copy; 2026 Dhondooo. MIT licensed. Free to use; if one helped and you feel like saying thanks, there's a
      <a href="https://patreon.com/dhondooo">Patreon</a>. Entirely optional.
      Styled in <a href="https://themes.dhondooo.com/blueprint/">Blueprint</a>.</p>
  </footer>

  <script src="/app.js" defer></script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with open(DATA, encoding="utf-8") as f:
        plugins = json.load(f)
    for p in plugins:
        if p["icon"] not in ICONS:
            sys.exit(f"{p['name']}: unknown icon {p['icon']!r}")
    page = render(plugins)
    current = open(TARGET, encoding="utf-8").read() if os.path.exists(TARGET) else None
    if args.check:
        if current != page:
            sys.exit("public/index.html is stale; run python3 site/build.py")
        print("public/index.html is up to date")
        return
    with open(TARGET, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Wrote public/index.html ({len(plugins)} plugins)")


if __name__ == "__main__":
    main()
