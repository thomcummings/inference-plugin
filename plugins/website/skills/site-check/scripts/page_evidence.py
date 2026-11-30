#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["beautifulsoup4", "lxml"]
# ///
"""Collect read-only evidence about one web page for the site-check skill.

    uv run page_evidence.py URL --out DIR [--render]

Writes to DIR:
  evidence.json   facts for every check in references/playbooks.md
  page-text.md    the page's readable text with its headings, for the judgement pass
  raw-text.md     the text a crawler that does not run JavaScript would see
  desktop.png, mobile.png   (with --render)

--render needs Playwright with a Chromium browser
(`uv run --with playwright page_evidence.py ...`). Without it, the rendered
checks are reported as "could not run".

Evidence only. This script never scores a page or decides whether copy is
good; the agent does that by reading page-text.md against the playbooks.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (compatible; site-check/0.1; read-only page check)"
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
           "Claude-User", "PerplexityBot", "Google-Extended", "CCBot", "Applebot-Extended"]
CHROME = ["nav", "header", "footer", "script", "style", "noscript", "svg", "template"]


def fetch(url: str, timeout: int = 20) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return {"status": r.status, "final_url": r.geturl(), "headers": {k.lower(): v for k, v in r.headers.items()},
                    "body": body.decode(r.headers.get_content_charset() or "utf-8", "replace"),
                    "bytes": len(body), "ms": round((time.time() - t0) * 1000)}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "final_url": url, "headers": {k.lower(): v for k, v in e.headers.items()},
                "body": "", "bytes": 0, "ms": round((time.time() - t0) * 1000)}
    except Exception as e:  # network refused, DNS, TLS
        return {"status": None, "error": str(e), "final_url": url, "headers": {}, "body": "", "bytes": 0, "ms": None}


BLOCKS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "blockquote", "td", "th", "figcaption", "summary", "dt", "dd", "label"}
CONTAINERS = BLOCKS | {"div", "section", "article", "aside", "ul", "ol", "table", "details", "form", "figure"}


def readable(soup: BeautifulSoup) -> tuple[str, int]:
    """Markdown-ish text of the main content in document order, and its word count."""
    s = BeautifulSoup(str(soup), "lxml")
    root = s.find("main") or s.body or s
    for t in root.find_all(CHROME):
        t.decompose()
    lines, taken = [], set()
    for el in root.find_all(True):
        if any(id(p) in taken for p in el.parents):
            continue
        is_block = el.name in BLOCKS and not (el.name in ("li", "td", "dd", "blockquote") and el.find(list(BLOCKS - {"label"})))
        # a div or span that holds words directly and no block children (common in builder-made pages)
        own = " ".join(t.strip() for t in el.find_all(string=True, recursive=False) if t.strip())
        is_leaf_text = (not is_block and el.name not in BLOCKS and len(own.split()) >= 2
                        and not el.find(list(CONTAINERS)))
        if not (is_block or is_leaf_text):
            continue
        txt = " ".join(el.get_text(" ", strip=True).split())
        if not txt:
            continue
        taken.add(id(el))
        if el.name[0] == "h" and el.name[1:].isdigit():
            lines.append(f"\n{'#' * int(el.name[1])} {txt}\n")
        elif el.name == "li":
            lines.append(f"- {txt}")
        else:
            lines.append(txt)
    text = "\n".join(lines).strip()
    return text, len(re.findall(r"\w+", text))


def page_facts(html: str, base: str, public: str | None = None) -> dict:
    soup = BeautifulSoup(html, "lxml")
    head = soup.head or soup

    def meta(**kw):
        el = head.find("meta", attrs=kw)
        return el.get("content", "").strip() if el else None

    jsonld, jsonld_errors = [], []
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(s.string or "")
            items = data if isinstance(data, list) else data.get("@graph", [data]) if isinstance(data, dict) else []
            for it in items:
                if isinstance(it, dict):
                    jsonld.append({"type": it.get("@type"), "name": it.get("name") or it.get("headline"),
                                   "keys": sorted(it.keys())[:25]})
        except Exception as e:
            jsonld_errors.append(str(e)[:120])

    headings = [{"level": int(h.name[1]), "text": " ".join(h.get_text(" ", strip=True).split())[:140]}
                for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])]
    skips = [f"h{a['level']} -> h{b['level']}" for a, b in zip(headings, headings[1:]) if b["level"] > a["level"] + 1]

    imgs = soup.find_all("img")
    no_alt = [i.get("src", "")[:100] for i in imgs if i.get("alt") is None]
    empty_alt = sum(1 for i in imgs if i.get("alt") is not None and not i.get("alt").strip())

    hosts = {urlparse(base).netloc, urlparse(public or base).netloc}
    links = [a.get("href", "") for a in soup.find_all("a")]
    internal = [l for l in links if l and not l.startswith(("#", "mailto:", "tel:", "javascript:"))
                and urlparse(urljoin(base, l)).netloc in hosts]
    external = [l for l in links if l.startswith("http") and urlparse(l).netloc not in hosts]
    vague = [" ".join(a.get_text(" ", strip=True).split()) for a in soup.find_all("a")
             if re.fullmatch(r"(click here|here|read more|learn more|more|link)", " ".join(a.get_text(" ", strip=True).split()).lower() or "x")]
    unnamed_links = sum(1 for a in soup.find_all("a") if not a.get_text(strip=True) and not a.get("aria-label")
                        and not a.find("img", alt=True) and not a.get("title"))
    unnamed_buttons = sum(1 for b in soup.find_all("button") if not b.get_text(strip=True) and not b.get("aria-label") and not b.get("title"))
    inputs = [i for i in soup.find_all(["input", "select", "textarea"]) if i.get("type") not in ("hidden", "submit", "button")]
    labelled_ids = {l.get("for") for l in soup.find_all("label") if l.get("for")}
    unlabelled = sum(1 for i in inputs if not (i.get("id") in labelled_ids or i.get("aria-label") or i.get("aria-labelledby")
                                               or i.find_parent("label") or i.get("title")))
    text, words = readable(soup)
    canon = head.find("link", rel="canonical")
    return {
        "title": (soup.title.get_text(strip=True) if soup.title else None),
        "meta_description": meta(name="description"),
        "meta_robots": meta(name="robots"),
        "canonical": urljoin(base, canon["href"]) if canon and canon.get("href") else None,
        "lang": (soup.html.get("lang") if soup.html else None),
        "viewport": meta(name="viewport"),
        "og": {k: meta(property=f"og:{k}") for k in ("title", "description", "image", "url", "type", "site_name")},
        "twitter": {k: meta(name=f"twitter:{k}") for k in ("card", "title", "description", "image")},
        "favicon": bool(head.find("link", rel=lambda r: r and "icon" in r)),
        "hreflang": [l.get("hreflang") for l in head.find_all("link", rel="alternate") if l.get("hreflang")],
        "jsonld": jsonld, "jsonld_errors": jsonld_errors,
        "headings": headings, "h1_count": sum(1 for h in headings if h["level"] == 1), "heading_skips": skips,
        "images": len(imgs), "images_missing_alt": len(no_alt), "images_missing_alt_sample": no_alt[:8],
        "images_empty_alt": empty_alt,
        "links_internal": len(internal), "links_external": len(external), "links_vague_text": vague[:8],
        "links_without_name": unnamed_links, "buttons_without_name": unnamed_buttons,
        "form_fields": len(inputs), "form_fields_unlabelled": unlabelled,
        "landmarks": {t: bool(soup.find(t) or soup.find(attrs={"role": r})) for t, r in
                      (("main", "main"), ("nav", "navigation"), ("header", "banner"), ("footer", "contentinfo"))},
        "skip_link": bool(soup.find("a", href=re.compile(r"^#(main|content|skip)"))),
        "words": words, "_text": text,
    }


def site_files(base: str, public: str | None = None) -> dict:
    root = f"{urlparse(base).scheme}://{urlparse(base).netloc}"
    out = {}
    r = fetch(root + "/robots.txt")
    out["robots_txt"] = {"status": r["status"]}
    if r["status"] == 200:
        body = r["body"]
        groups, current = {}, []
        for line in body.splitlines():
            line = line.split("#")[0].strip()
            if not line or ":" not in line:
                continue
            k, v = [x.strip() for x in line.split(":", 1)]
            if k.lower() == "user-agent":
                current = [v] if not current or groups.get(current[-1]) else current + [v]
                for a in current:
                    groups.setdefault(a, [])
            elif k.lower() in ("allow", "disallow"):
                for a in current:
                    groups.setdefault(a, []).append(f"{k.lower()}: {v}")
        out["robots_txt"]["sitemaps"] = re.findall(r"(?im)^sitemap:\s*(\S+)", body)
        out["robots_txt"]["all_bots"] = groups.get("*", [])
        out["robots_txt"]["ai_bots"] = {b: groups.get(b, "inherits *") for b in AI_BOTS}
        path = urlparse(base).path or "/"
        def blocked(rules):
            if not isinstance(rules, list):
                rules = groups.get("*", [])
            best = ("allow", -1)
            for rule in rules:
                kind, p = rule.split(": ", 1)
                if p and path.startswith(p) and len(p) > best[1]:
                    best = (kind, len(p))
            return best[0] == "disallow"
        out["robots_txt"]["page_blocked_for"] = [b for b in ["*"] + AI_BOTS if blocked(groups.get(b, "inherits *") if b != "*" else groups.get("*", []))]
    sm_urls = (out.get("robots_txt", {}).get("sitemaps") or []) or [root + "/sitemap.xml"]
    if public and urlparse(sm_urls[0]).netloc == urlparse(public).netloc:  # staging copy: read its own sitemap
        sm_urls = [root + urlparse(sm_urls[0]).path]
    s = fetch(sm_urls[0])
    locs = re.findall(r"<loc>\s*([^<]+?)\s*</loc>", s["body"]) if s["status"] == 200 else []
    norm = lambda u: (urlparse(u).path.rstrip("/").removesuffix(".html").removesuffix("/index") or "/")
    out["sitemap"] = {"url": sm_urls[0], "status": s["status"], "urls": len(locs),
                      "lists_this_page": any(norm(l) == norm(base) for l in locs) if locs else None,
                      "is_index": "<sitemapindex" in s["body"]}
    l = fetch(root + "/llms.txt")
    out["llms_txt"] = {"status": l["status"], "bytes": l["bytes"],
                       "starts_with_h1": l["body"].lstrip().startswith("# ") if l["status"] == 200 else None}
    return out


RENDER_JS = r"""() => {
  const vis = el => { const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return false;
    if (el.checkVisibility) return el.checkVisibility({opacityProperty: true, visibilityProperty: true});
    const s = getComputedStyle(el); return s.visibility !== 'hidden' && s.display !== 'none' && s.opacity !== '0'; };
  const rgb = c => { const m = c.match(/[\d.]+/g); return m ? m.map(Number) : [0,0,0,0]; };
  const lum = ([r,g,b]) => { const f = v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
  const bgOf = el => { let e = el; while (e) { const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;
      const c = rgb(s.backgroundColor); if (c.length < 4 || c[3] > 0.9) return c;
      if (['fixed', 'sticky', 'absolute'].includes(s.position)) return null;  // floats over content we can't see
      e = e.parentElement; }
    return [255,255,255,1]; };
  const fails = [], small = [];
  let checked = 0, unknown = 0;
  for (const el of document.querySelectorAll('body *')) {
    if (!vis(el)) continue;
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    if (!own) continue;
    const s = getComputedStyle(el); const size = parseFloat(s.fontSize);
    if (size < 12) small.push((el.innerText||'').trim().slice(0,50) + ` (${size}px)`);
    const bg = bgOf(el); if (!bg) { unknown++; continue; }
    const fg = rgb(s.color); if (fg.length > 3 && fg[3] < 0.5) { unknown++; continue; }
    checked++;
    const L1 = lum(fg), L2 = lum(bg); const ratio = (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const large = size >= 24 || (size >= 18.66 && parseInt(s.fontWeight) >= 700);
    const hex = c => '#' + c.slice(0,3).map(v => Math.round(v).toString(16).padStart(2,'0')).join('');
    if (ratio < (large ? 3 : 4.5)) fails.push(`${(el.innerText||'').trim().slice(0,50)} (${ratio.toFixed(2)}:1, ${size}px, ${hex(fg)} on ${hex(bg)})`);
  }
  const taps = [...document.querySelectorAll('a,button,input,select,textarea,[role=button]')].filter(vis)
    .filter(e => { const r = e.getBoundingClientRect(); return r.width < 24 || r.height < 24; })
    .map(e => (e.innerText || e.getAttribute('aria-label') || e.tagName).trim().slice(0,40));
  const nav = performance.getEntriesByType('navigation')[0] || {};
  const res = performance.getEntriesByType('resource');
  return { overflow_x: document.documentElement.scrollWidth > window.innerWidth + 1,
    page_height: document.documentElement.scrollHeight,
    contrast_checked: checked, contrast_unknown: unknown, contrast_fails: fails.slice(0, 15), contrast_fail_count: fails.length,
    small_text: small.slice(0, 10), small_text_count: small.length,
    small_tap_targets: taps.slice(0, 10), small_tap_target_count: taps.length,
    dom_content_loaded_ms: Math.round(nav.domContentLoadedEventEnd || 0), load_ms: Math.round(nav.loadEventEnd || 0),
    requests: res.length + 1,
    transfer_kb: Math.round((res.reduce((a, r) => a + (r.transferSize || 0), 0) + (nav.transferSize || 0)) / 1024),
    lcp_ms: window.__lcp ? Math.round(window.__lcp) : null,
    cls: window.__cls != null ? Math.round(window.__cls * 1000) / 1000 : null };
}"""

OBSERVERS = """window.__cls = 0;
new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({type: 'layout-shift', buffered: true});"""


def render(url: str, out: Path, page_hook=None) -> dict:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return {"available": False, "reason": "Playwright not installed; run with `uv run --with playwright`"}
    res = {"available": True}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, vp in (("desktop", {"width": 1440, "height": 900}), ("mobile", {"width": 390, "height": 844})):
            ctx = browser.new_context(viewport=vp, user_agent=UA, device_scale_factor=1, is_mobile=name == "mobile")
            page = ctx.new_page()
            page.add_init_script(OBSERVERS)
            if page_hook:
                page_hook(page)
            errors = []
            page.on("console", lambda m: errors.append(m.text[:160]) if m.type == "error" else None)
            failed = []
            page.on("requestfailed", lambda r: failed.append(r.url[:120]))
            try:
                page.goto(url, wait_until="load", timeout=45000)
                page.wait_for_timeout(1000)
                # scroll through once so lazy images and scroll-triggered reveals settle, then return to the top
                page.evaluate("""async () => { const h = document.documentElement.scrollHeight;
                  for (let y = 0; y < h; y += Math.round(innerHeight * 0.7)) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
                  scrollTo(0, h); await new Promise(r => setTimeout(r, 400)); }""")
                data = page.evaluate(RENDER_JS)
                page.evaluate("scrollTo(0, 0)")
                page.wait_for_timeout(600)
            except Exception as e:
                res[name] = {"error": str(e)[:200]}
                ctx.close()
                continue
            data["console_errors"] = errors[:8]
            data["failed_requests"] = failed[:8]
            page.screenshot(path=str(out / f"{name}.png"), full_page=True)
            if name == "desktop":
                res["html"] = page.content()
            res[name] = data
            ctx.close()
        browser.close()
    return res


def main(argv=None, page_hook=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url")
    ap.add_argument("--out", required=True)
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--site-url", help="public address of the page, when URL is a staging or preview copy")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    r = fetch(a.url)
    ev = {"url": a.url, "site_url": a.site_url or a.url, "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
          "http": {"status": r["status"], "final_url": r["final_url"], "error": r.get("error"), "ms": r["ms"],
                   "html_kb": round(r["bytes"] / 1024),
                   "headers": {k: v for k, v in r["headers"].items() if k in (
                       "content-type", "x-robots-tag", "cache-control", "strict-transport-security",
                       "content-security-policy", "x-content-type-options", "link")}}}
    if not r["body"]:
        ev["fatal"] = "Could not fetch the page"
        (out / "evidence.json").write_text(json.dumps(ev, indent=2))
        print(json.dumps(ev, indent=2))
        return 2

    raw = page_facts(r["body"], r["final_url"], a.site_url)
    (out / "raw-text.md").write_text(raw.pop("_text"))
    ev["raw"] = raw
    ev["site"] = site_files(r["final_url"], a.site_url)

    if a.render:
        rend = render(r["final_url"], out, page_hook)
        html = rend.pop("html", None)
        ev["rendered"] = rend
        if html:
            rf = page_facts(html, r["final_url"], a.site_url)
            (out / "page-text.md").write_text(rf.pop("_text"))
            ev["rendered"]["words"] = rf["words"]
            ev["rendered"]["h1_count"] = rf["h1_count"]
            ev["rendered"]["headings"] = rf["headings"]
            ev["raw_vs_rendered_words"] = round(raw["words"] / rf["words"], 2) if rf["words"] else None
            for k in ("title", "meta_description", "canonical", "jsonld"):
                if rf[k] != raw[k]:
                    ev.setdefault("changed_by_javascript", []).append(k)
    else:
        ev["rendered"] = {"available": False, "reason": "run with --render"}
        (out / "page-text.md").write_text((out / "raw-text.md").read_text())

    (out / "evidence.json").write_text(json.dumps(ev, indent=2, ensure_ascii=False))
    summary = {k: ev[k] for k in ("url", "http")}
    summary["words_raw"] = raw["words"]
    summary["words_rendered"] = ev["rendered"].get("words")
    print(json.dumps(summary, indent=2))
    print(f"Wrote {out}/evidence.json, page-text.md, raw-text.md" + (", desktop.png, mobile.png" if a.render else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
