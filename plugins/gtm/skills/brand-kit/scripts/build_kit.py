#!/usr/bin/env python3
"""Validate a brand kit and generate its derived files.

Usage:
  build_kit.py KIT_FOLDER

Reads KIT_FOLDER/brand-kit.json, checks every colour and face has a role and
a use, then writes KIT_FOLDER/tokens.css, KIT_FOLDER/tokens.json (Design
Tokens Community Group format) and KIT_FOLDER/manifest.json (every file in
the kit with its SHA-256 and the kit version). Warns when files changed
since the last manifest but the version did not. Standard library only.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
GENERATED = {"tokens.css", "tokens.json", "manifest.json"}


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(name).lower()).strip("-")


def validate(kit: dict) -> list[str]:
    problems = []
    meta = kit.get("kit", {})
    for field in ("brand", "version", "owner"):
        if not meta.get(field):
            problems.append(f"kit.{field} is missing")
    if not re.match(r"^\d+\.\d+\.\d+$", str(meta.get("version", ""))):
        problems.append("kit.version should look like 1.2.3")
    colors = kit.get("color", {})
    if not colors:
        problems.append("no colours defined")
    for name, c in colors.items():
        if not HEX.match(str(c.get("value", ""))):
            problems.append(f"color.{name}.value is not a hex colour")
        if not c.get("role"):
            problems.append(f"color.{name} has no role (name colours by their job)")
        if not c.get("use"):
            problems.append(f"color.{name} has no use rule")
        if not c.get("neutral") and "max_coverage" not in c and not c.get("only_in"):
            problems.append(f"color.{name} is not neutral and has neither a max_coverage quota nor an only_in scope")
        for key in ("only_in", "quota_exempt"):
            if key in c and not (isinstance(c[key], list) and all(isinstance(x, str) for x in c[key])):
                problems.append(f"color.{name}.{key} must be a list of CSS selectors")
        cov = c.get("max_coverage")
        if cov is not None and not (0 < float(cov) <= 1):
            problems.append(f"color.{name}.max_coverage must be between 0 and 1")
    for name, t in kit.get("type", {}).items():
        if not t.get("family"):
            problems.append(f"type.{name} has no family")
        if not t.get("role"):
            problems.append(f"type.{name} has no role")
        if "only_in" in t and not (isinstance(t["only_in"], list) and all(isinstance(x, str) for x in t["only_in"])):
            problems.append(f"type.{name}.only_in must be a list of CSS selectors")
    return problems


def css(kit: dict) -> str:
    meta = kit["kit"]
    out = [
        f"/* {meta['brand']} brand kit {meta['version']}. Generated from brand-kit.json by build_kit.py.",
        "   Do not edit by hand: change brand-kit.json and rebuild. */",
        ":root {",
    ]
    for name, c in kit.get("color", {}).items():
        out.append(f"  --color-{slug(name)}: {c['value']}; /* {c.get('role', '')}. Use: {c.get('use', '')} */")
    for name, t in kit.get("type", {}).items():
        fam = f"'{t['family']}'" + (f", {t['fallback']}" if t.get("fallback") else "")
        out.append(f"  --font-{slug(name)}: {fam}; /* {t.get('role', '')} */")
    for group in ("size", "space", "radius", "layout"):
        for name, v in kit.get(group, {}).items():
            out.append(f"  --{group}-{slug(name)}: {v};")
    out.append("}")
    return "\n".join(out) + "\n"


def dtcg(kit: dict) -> dict:
    tokens: dict = {"color": {}, "font": {}}
    for name, c in kit.get("color", {}).items():
        desc = "; ".join(x for x in (c.get("role"), "Use: " + c["use"] if c.get("use") else "", "Never: " + c["never"] if c.get("never") else "") if x)
        tokens["color"][name] = {"$type": "color", "$value": c["value"], "$description": desc}
    for name, t in kit.get("type", {}).items():
        fams = [t["family"]] + [f.strip() for f in str(t.get("fallback", "")).split(",") if f.strip()]
        tokens["font"][name] = {"$type": "fontFamily", "$value": fams, "$description": t.get("role", "")}
    for group, typ in (("size", "dimension"), ("space", "dimension"), ("radius", "dimension"), ("layout", "dimension")):
        if kit.get(group):
            tokens[group] = {k: {"$type": typ, "$value": v} for k, v in kit[group].items()}
    return tokens


def file_hashes(folder: Path) -> dict:
    out = {}
    for p in sorted(folder.rglob("*")):
        if p.is_file() and p.name not in GENERATED and ".git" not in p.parts and "__pycache__" not in p.parts:
            out[str(p.relative_to(folder))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    src = folder / "brand-kit.json"
    if not src.exists():
        print(f"error: {src} not found")
        return 2
    kit = json.loads(src.read_text())
    problems = validate(kit)
    if problems:
        print("brand-kit.json needs fixing:")
        for p in problems:
            print(f"  - {p}")
        return 1

    (folder / "tokens.css").write_text(css(kit))
    (folder / "tokens.json").write_text(json.dumps(dtcg(kit), indent=2) + "\n")

    version = kit["kit"]["version"]
    hashes = file_hashes(folder)
    old_path = folder / "manifest.json"
    if old_path.exists():
        old = json.loads(old_path.read_text())
        changed = sorted(k for k in set(hashes) | set(old.get("files", {})) if hashes.get(k) != old.get("files", {}).get(k))
        if changed and old.get("version") == version:
            print(f"warning: {len(changed)} file(s) changed but the kit version is still {version}. Bump it and add a CHANGELOG entry:")
            for k in changed:
                print(f"  - {k}")
        elif changed:
            print(f"{len(changed)} file(s) changed since {old.get('version')}: {', '.join(changed)}")
    manifest = {
        "brand": kit["kit"]["brand"],
        "version": version,
        "owner": kit["kit"]["owner"],
        "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files": hashes,
    }
    old_path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"ok: {kit['kit']['brand']} kit {version}: tokens.css, tokens.json, manifest.json ({len(hashes)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
