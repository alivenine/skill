"""UI text and control audit for a web page.
Usage: python3 ui_text_audit.py <url-or-html-file> [width]
Prints visible UI text with word counts, flags strings over budget, checks the page
title, counts visible actions per region and the actions inside closed menus, so you can
spot clutter and prove that a cleaner version still reaches every function."""
import sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright

target = sys.argv[1]
width = int(sys.argv[2]) if len(sys.argv) > 2 else 1280
url = target if "://" in target else Path(target).resolve().as_uri()

JS = r"""
() => {
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const txt = el => (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim();
  const kind = el => {
    const t = el.tagName.toLowerCase(), role = el.getAttribute('role') || '';
    if (t === 'button' || t === 'summary' || role === 'button' || role === 'menuitem' || (t === 'input' && ['button','submit'].includes(el.type))) return 'button';
    if (t === 'a') return 'link';
    if (/^h[1-6]$/.test(t)) return 'heading';
    if (t === 'th') return 'column';
    if (t === 'label' || t === 'legend') return 'label';
    if (role === 'tab') return 'tab';
    return 'text';
  };
  const out = [];
  const sel = 'button,summary,[role=button],[role=menuitem],input[type=button],input[type=submit],a,h1,h2,h3,h4,h5,h6,label,legend,[role=tab],p,li,small,span,td,th,figcaption';
  const words = s => (s.match(/[\p{L}\p{N}][\p{L}\p{N}'’.-]*/gu) || []).length;  // symbols like ▾ … × are not words
  const hidden = [];
  for (const el of document.querySelectorAll(sel)) {
    const k = kind(el);
    if (!vis(el)) { if (k === 'button' || k === 'link') { const h = txt(el) || el.textContent.trim(); if (h) hidden.push(h); } continue; }
    // skip wrapper text that just repeats a child we already capture
    if (k === 'text' && el.querySelector(sel)) continue;
    const s = txt(el); if (!s) continue;
    const region = el.closest('header,nav,footer,aside,main,section,form,dialog,[role=toolbar]');
    out.push({kind: k, text: s, words: words(s),
              region: region ? (region.id || region.className || region.tagName).toString().slice(0, 40) : 'body'});
  }
  const h1 = document.querySelector('h1');
  return {items: out, hidden, title: h1 ? txt(h1) : document.title};
}
"""

LIMITS = {"button": 3, "link": 4, "tab": 1, "label": 4, "column": 2, "heading": 8, "text": 20}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": width, "height": 900})
    pg.goto(url); pg.wait_for_timeout(300)
    res = pg.evaluate(JS)
    items, hidden, title = res["items"], res["hidden"], res["title"]
    b.close()

total = sum(i["words"] for i in items)
flags = [i for i in items if i["words"] > LIMITS[i["kind"]]]
actions = {}
for i in items:
    if i["kind"] in ("button", "link"):
        actions.setdefault(i["region"], []).append(i["text"])
print(json.dumps({
    "visible_words": total,
    "page_title": {"text": title, "chars": len(title), "over_15_chars": len(title) >= 15},
    "strings": len(items),
    "too_long": [{"kind": i["kind"], "words": i["words"], "limit": LIMITS[i["kind"]], "text": i["text"][:120]} for i in flags],
    "actions_per_region": {r: {"count": len(a), "labels": a} for r, a in actions.items()},
    "actions_in_closed_menus": {"count": len(hidden), "labels": hidden},
    "actions_total": sum(len(a) for a in actions.values()) + len(hidden),
}, indent=1, ensure_ascii=False))
