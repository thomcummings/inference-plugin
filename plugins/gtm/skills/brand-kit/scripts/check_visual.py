#!/usr/bin/env python3
"""Check a rendered asset against a brand kit's visual limits.

Usage:
  check_visual.py --kit brand-kit.json TARGET [--out report.md] [--shots DIR] [--size 1200x630]

TARGET is an HTML file, a URL, or an image (.png .jpg .jpeg .webp).

HTML and URLs (needs Playwright for Python: pip install playwright, then
playwright install chromium) are rendered at each width in checks.widths (or
once at --size for fixed-size assets such as share cards and ads) and checked
for:
  - colours in use that are not in the kit (text, backgrounds, borders)
  - scoped colours (only_in) used outside the places they're allowed
  - text contrast below checks.min_contrast (or min_contrast_large)
  - fonts not in the kit, faces used outside their role (only_in) and
    faces used below their min_px
  - text smaller than checks.min_text_px
  - pixel coverage of every colour with a max_coverage quota, on the first
    screen and on the whole page, leaving out the components the quota
    allows (quota_exempt) and using max_coverage_narrow under 600px

Images (needs Pillow) are checked for quota coverage and for large areas of
colour that are not in the kit.

Comments only; it never edits the asset. Rules that need taste (one moment
per screen, hierarchy, imagery style, use of the mark) stay with a person.
Exit code 1 when anything is flagged. Set CHROMIUM_PATH to use a Chromium
already installed elsewhere.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp")
MAX_EXAMPLES = 8
NARROW = 600

COLLECT_JS = r"""
(scopes) => {
  const out = {text: [], fills: [], exempt: {}};
  const vis = (el, s) => {
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05;
  };
  const desc = el => {
    let d = el.tagName.toLowerCase();
    if (el.id) d += '#' + el.id;
    const c = (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2);
    if (c.length) d += '.' + c.join('.');
    return d;
  };
  const inside = el => scopes.map((sel, i) => { try { return el.closest(sel) ? i : -1; } catch (e) { return -1; } }).filter(i => i >= 0);
  const effBg = el => {
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== 'none') return {bg: null, image: true};
      const m = s.backgroundColor.match(/rgba?\(([^)]+)\)/);
      if (m) {
        const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
        const a = p.length > 3 ? p[3] : 1;
        if (a > 0.5) return {bg: s.backgroundColor, image: false};
      }
    }
    return {bg: 'rgb(255, 255, 255)', image: false};
  };
  scopes.forEach((sel, i) => {
    let els = [];
    try { els = [...document.querySelectorAll(sel)]; } catch (e) {}
    out.exempt[i] = els.map(e => { const r = e.getBoundingClientRect(); return [r.left, r.top + scrollY, r.width, r.height]; }).filter(r => r[2] > 0 && r[3] > 0);
  });
  for (const el of document.querySelectorAll('body *')) {
    const s = getComputedStyle(el);
    if (!vis(el, s)) continue;
    const r = el.getBoundingClientRect();
    const area = r.width * r.height;
    const at = inside(el);
    out.fills.push({kind: 'background', color: s.backgroundColor, area, el: desc(el), at});
    if (parseFloat(s.borderTopWidth) >= 1 && s.borderTopStyle !== 'none') out.fills.push({kind: 'border', color: s.borderTopColor, area: r.width, el: desc(el), at});
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
    if (!own) continue;
    const b = effBg(el);
    out.text.push({
      el: desc(el), tag: el.tagName.toLowerCase(), at,
      text: [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').slice(0, 60),
      color: s.color, bg: b.bg, bgImage: b.image,
      family: s.fontFamily, size: parseFloat(s.fontSize), weight: parseInt(s.fontWeight, 10) || 400,
    });
  }
  return out;
}
"""


# ---------- colour helpers ----------

def parse_color(s: str):
    """Return (r, g, b, a) from a hex or rgb()/rgba() string, or None."""
    if not s:
        return None
    s = s.strip()
    if s.startswith("#"):
        h = s[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        if len(h) not in (6, 8):
            return None
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
    m = re.match(r"rgba?\(([^)]+)\)", s)
    if not m:
        return None
    parts = [p for p in re.split(r"[ ,/]+", m.group(1)) if p]
    try:
        vals = [float(p.rstrip("%")) for p in parts]
    except ValueError:
        return None
    a = vals[3] if len(vals) > 3 else 1.0
    return (int(vals[0]), int(vals[1]), int(vals[2]), a)


def over(fg, bg):
    a = fg[3]
    return tuple(round(fg[i] * a + bg[i] * (1 - a)) for i in range(3)) + (1.0,)


def dist(c1, c2) -> float:
    return sum((c1[i] - c2[i]) ** 2 for i in range(3)) ** 0.5


def luminance(c) -> float:
    def ch(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])


def contrast(c1, c2) -> float:
    l1, l2 = sorted((luminance(c1), luminance(c2)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def hexs(c) -> str:
    return "#{:02X}{:02X}{:02X}".format(*c[:3])


# ---------- kit ----------

class Kit:
    def __init__(self, data: dict):
        self.data = data
        self.version = data.get("kit", {}).get("version", "?")
        colors = data.get("color", {})
        self.palette = {n: parse_color(c["value"]) for n, c in colors.items()}
        self.quotas = {n: float(c["max_coverage"]) for n, c in colors.items() if "max_coverage" in c}
        self.quotas_narrow = {n: float(c.get("max_coverage_narrow", c["max_coverage"])) for n, c in colors.items() if "max_coverage" in c}
        ch = data.get("checks", {})
        self.tol = float(ch.get("palette_tolerance", 18))
        self.min_contrast = float(ch.get("min_contrast", 4.5))
        self.min_contrast_large = float(ch.get("min_contrast_large", 3.0))
        self.min_text = float(ch.get("min_text_px", 12))
        self.widths = ch.get("widths", [1440, 390])
        self.ignore_fonts = {f.lower() for f in ch.get("ignore_fonts", [])}
        # Every selector the kit names, in one list the page script tests against.
        self.scopes: list[str] = []
        self.color_only = {n: self._idx(c["only_in"]) for n, c in colors.items() if c.get("only_in")}
        self.color_exempt = {n: self._idx(c["quota_exempt"]) for n, c in colors.items() if c.get("quota_exempt")}
        self.faces = {}
        for name, t in data.get("type", {}).items():
            face = {
                "role": name, "min_px": t.get("min_px"),
                "only": self._idx(t["only_in"]) if t.get("only_in") else None,
                "only_txt": ", ".join(t.get("only_in", [])),
            }
            # aliases: other names the same face goes by in CSS (e.g. "PP Mori" for "PP Mori Book").
            for fam in [t["family"], *t.get("aliases", [])]:
                self.faces[fam.lower()] = face

    def _idx(self, sels) -> set:
        out = set()
        for s in sels or []:
            if s not in self.scopes:
                self.scopes.append(s)
            out.add(self.scopes.index(s))
        return out

    def nearest(self, c):
        best = min(self.palette.items(), key=lambda kv: dist(kv[1], c))
        return best[0], dist(best[1], c)


# ---------- findings ----------

class Report:
    def __init__(self):
        self.groups: dict[str, list[str]] = {}
        self.notes: list[str] = []

    def add(self, kind: str, line: str):
        lst = self.groups.setdefault(kind, [])
        if line not in lst:
            lst.append(line)

    def flagged(self) -> int:
        return sum(len(v) for v in self.groups.values())

    def render(self, title: str) -> str:
        out = [f"# Visual check: {title}", ""]
        if not self.groups:
            out.append("No flags on the checks this script runs.")
        for kind, lines in self.groups.items():
            out.append(f"## {kind} ({len(lines)})")
            out += [f"- {l}" for l in lines[:MAX_EXAMPLES]]
            if len(lines) > MAX_EXAMPLES:
                out.append(f"- …and {len(lines) - MAX_EXAMPLES} more")
            out.append("")
        if self.notes:
            out.append("## Notes")
            out += [f"- {n}" for n in self.notes]
            out.append("")
        out.append("Still for a person: one moment per screen, hierarchy, imagery style, use of the mark, fit for the brief.")
        return "\n".join(out)


def coverage(img, kit: Kit, rep: Report, label: str, narrow: bool = False, exempt=None, scale: float = 1.0):
    """Pixel share of each quota colour in a PIL image, leaving out exempt rects.

    exempt maps a colour name to rects [x, y, w, h] in page CSS pixels; scale
    converts CSS pixels to this image's pixels. Exempt rects are measured on
    the whole page, so they line up with a full-page shot and with the first
    screen of an unscrolled page.
    """
    rgb = img.convert("RGB")
    w0, h0 = rgb.size
    small = rgb.copy()
    small.thumbnail((480, 480))
    fx, fy = small.width / w0, small.height / h0
    px = small.load()
    quotas = kit.quotas_narrow if narrow else kit.quotas
    # Give each pixel to its nearest kit colour, so a near-white wash and the
    # page background are never both counted for the same pixel.
    cache: dict = {}

    def owner(c):
        if c not in cache:
            name, d = kit.nearest(c)
            cache[c] = name if d <= kit.tol else None
        return cache[c]

    for name, limit in quotas.items():
        skip = [(x * scale * fx, y * scale * fy, (x + w) * scale * fx, (y + h) * scale * fy)
                for (x, y, w, h) in (exempt or {}).get(name, [])]
        hit = total = 0
        for j in range(small.height):
            for i in range(small.width):
                if any(a <= i <= c and b <= j <= d for a, b, c, d in skip):
                    continue
                total += 1
                if owner(px[i, j]) == name:
                    hit += 1
        share = hit / (total or 1)
        note = ", allowed components left out" if skip else ""
        line = f"{label}: `{name}` covers {share:.1%} (limit {limit:.0%}{note})"
        if share > limit:
            rep.add("Quota exceeded", line)
        else:
            rep.notes.append(line)


# ---------- HTML / URL ----------

def check_page(target: str, kit: Kit, rep: Report, shots: Path | None, size: tuple | None = None):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("check_visual.py needs Playwright for HTML and URLs: pip install playwright && playwright install chromium")
    from io import BytesIO
    try:
        from PIL import Image
    except ImportError:
        Image = None
        rep.notes.append("Pillow not installed: quota coverage skipped (pip install pillow).")

    url = target if re.match(r"^https?://", target) else Path(target).resolve().as_uri()
    with sync_playwright() as p:
        exe = os.environ.get("CHROMIUM_PATH")
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        frames = [size] if size else [(w, 900 if w > NARROW else 844) for w in kit.widths]
        for w, vh in frames:
            page = browser.new_page(viewport={"width": int(w), "height": vh})
            page.goto(url, wait_until="load")
            page.wait_for_timeout(800)
            data = page.evaluate(COLLECT_JS, kit.scopes)
            label = f"{w}px"
            check_styles(data, kit, rep, label)
            if Image:
                ex = data["exempt"]
                exempt = {n: [r for i in idx for r in ex.get(str(i), [])] for n, idx in kit.color_exempt.items()}
                first = Image.open(BytesIO(page.screenshot()))
                full = Image.open(BytesIO(page.screenshot(full_page=True)))
                narrow = w < NARROW
                coverage(first, kit, rep, f"{label} first screen", narrow, exempt, first.width / w)
                coverage(full, kit, rep, f"{label} whole page", narrow, exempt, full.width / w)
                if shots:
                    shots.mkdir(parents=True, exist_ok=True)
                    full.save(shots / f"check-{w}.png")
            page.close()
        browser.close()


def check_styles(data: dict, kit: Kit, rep: Report, label: str):
    white = (255, 255, 255, 1.0)

    def colour_ok(c, at, where: str) -> None:
        name, d = kit.nearest(c)
        if d > kit.tol:
            rep.add("Colours not in the kit", f"{hexs(c)} as {where} (nearest `{name}`, {label})")
        elif name in kit.color_only and not (kit.color_only[name] & set(at)):
            allowed = ", ".join(kit.scopes[i] for i in sorted(kit.color_only[name]))
            rep.add("Scoped colours outside their place", f"`{name}` as {where}, allowed only in {allowed} ({label})")

    for f in data["fills"]:
        c = parse_color(f["color"])
        if not c or c[3] <= 0.5:
            continue
        colour_ok(c, f["at"], f"{f['kind']} on `{f['el']}`")
    for t in data["text"]:
        fg = parse_color(t["color"])
        if fg and fg[3] > 0.5:
            colour_ok(over(fg, white) if fg[3] < 1 else fg, t["at"], f"text on `{t['el']}` \"{t['text'][:40]}\"")
        if fg and t["bg"] and not t["bgImage"]:
            bg = parse_color(t["bg"])
            if bg:
                bg = over(bg, white) if bg[3] < 1 else bg
                ratio = contrast(over(fg, bg), bg)
                large = t["size"] >= 24 or (t["size"] >= 18.66 and t["weight"] >= 700)
                need = kit.min_contrast_large if large else kit.min_contrast
                if ratio < need:
                    rep.add("Contrast below the minimum", f"{ratio:.2f}:1 (needs {need}) on `{t['el']}` \"{t['text'][:40]}\" {hexs(fg)} on {hexs(bg)} ({label})")
        elif t["bgImage"]:
            rep.add("Text on an image or gradient (check contrast by eye)", f"`{t['el']}` \"{t['text'][:40]}\" ({label})")
        fam = t["family"].split(",")[0].strip().strip("'\"")
        if fam.lower() not in kit.faces and fam.lower() not in kit.ignore_fonts:
            rep.add("Fonts not in the kit", f"{fam} on `{t['el']}` \"{t['text'][:40]}\" ({label})")
        face = kit.faces.get(fam.lower())
        if face and face["only"] is not None and not (face["only"] & set(t["at"])):
            rep.add("Face used outside its role", f"{fam} ({face['role']}, only in {face['only_txt']}) on `{t['el']}` \"{t['text'][:40]}\" ({label})")
        if face and face.get("min_px") and t["size"] < float(face["min_px"]):
            rep.add("Face used below its minimum size", f"{fam} ({face['role']}) at {t['size']:.0f}px, minimum {face['min_px']}px, on `{t['el']}` \"{t['text'][:40]}\" ({label})")
        if t["size"] < kit.min_text:
            rep.add("Text below the minimum size", f"{t['size']:.0f}px on `{t['el']}` \"{t['text'][:40]}\" ({label})")


# ---------- images ----------

def check_image(target: str, kit: Kit, rep: Report):
    try:
        from PIL import Image
    except ImportError:
        sys.exit("check_visual.py needs Pillow for images: pip install pillow")
    img = Image.open(target).convert("RGB")
    coverage(img, kit, rep, "image")
    small = img.copy()
    small.thumbnail((240, 240))
    q = small.quantize(colors=12, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    counts = q.getcolors() or []
    total = sum(c for c, _ in counts) or 1
    for count, idx in sorted(counts, reverse=True):
        share = count / total
        c = tuple(pal[idx * 3: idx * 3 + 3]) + (1.0,)
        name, d = kit.nearest(c)
        if share >= 0.03 and d > kit.tol * 1.5:
            rep.add("Large areas of colour not in the kit", f"{hexs(c)} covers {share:.0%} (nearest `{name}`). If it's photography or product UI, check by eye")
    rep.notes.append("Image mode checks colour only: contrast, fonts, roles, scopes and text size need the HTML source or a person, and allowed components can't be left out of quotas.")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit", required=True)
    ap.add_argument("target")
    ap.add_argument("--out", help="write the report to this file as well")
    ap.add_argument("--shots", help="save full-page screenshots here (HTML/URL only)")
    ap.add_argument("--size", help="fixed-size asset (share card, ad, slide): render once at WIDTHxHEIGHT, e.g. 1200x630, instead of checks.widths")
    a = ap.parse_args()
    kit = Kit(json.loads(Path(a.kit).read_text()))
    rep = Report()
    if a.target.lower().endswith(IMAGE_EXT):
        check_image(a.target, kit, rep)
    else:
        size = tuple(int(n) for n in a.size.lower().split("x")) if a.size else None
        check_page(a.target, kit, rep, Path(a.shots) if a.shots else None, size)
    text = rep.render(f"{a.target} (kit {kit.version})")
    print(text)
    if a.out:
        Path(a.out).write_text(text + "\n")
    return 1 if rep.flagged() else 0


if __name__ == "__main__":
    sys.exit(main())
