#!/usr/bin/env python3
"""Check copy against a brand kit's never list and preferred terms.

Usage:
  check_copy.py --kit brand-kit.json FILE [FILE ...]

FILE can be text, markdown or HTML (tags are stripped). Reports each banned
phrase and each term with a preferred alternative, with its line. Comments
only; it never rewrites. Judgement on voice belongs to a voice check, and
claims to a proof check. Exit code 1 when anything is flagged. Standard
library only.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path


def strip_html(text: str) -> str:
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", text)
    text = re.sub(r"(?s)<[^>]+>", "\n", text)
    return html.unescape(text)


def pattern(phrase: str) -> re.Pattern:
    words = [re.escape(w) for w in phrase.split()]
    return re.compile(r"(?<![\w-])" + r"\s+".join(words) + r"(?![\w-])", re.IGNORECASE)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit", required=True)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    kit = json.loads(Path(a.kit).read_text())
    copy = kit.get("copy", {})
    never = [(p, pattern(p), None) for p in copy.get("never", [])]
    prefer = [(p, pattern(p), alt) for p, alt in copy.get("prefer", {}).items()]
    version = kit.get("kit", {}).get("version", "?")

    total = 0
    for f in a.files:
        raw = Path(f).read_text(errors="replace")
        text = strip_html(raw) if f.lower().endswith((".html", ".htm")) else raw
        findings = []
        for n, line in enumerate(text.splitlines(), 1):
            for phrase, rx, _ in never:
                for m in rx.finditer(line):
                    findings.append(f"  - line {n}: \"{m.group(0)}\" is on the never list. Context: {line.strip()[:120]}")
            for phrase, rx, alt in prefer:
                for m in rx.finditer(line):
                    findings.append(f"  - line {n}: \"{m.group(0)}\": {alt}. Context: {line.strip()[:120]}")
        total += len(findings)
        print(f"## {f} (kit {version})")
        print("\n".join(findings) if findings else "  No banned phrases or flagged terms.")
    print(f"\n{total} finding(s). This check covers the never list and preferred terms only; run a voice check for tone and a proof check for claims.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
