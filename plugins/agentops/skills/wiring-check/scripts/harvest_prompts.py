#!/usr/bin/env python3
"""Extract a person's own prompts from LLM chat history and group the repeats.

Reads, from any mix of paths:
  - Claude Code session files (*.jsonl, e.g. ~/.claude/projects/<project>/*.jsonl)
  - a claude.ai or ChatGPT data export's conversations.json
  - any other *.jsonl with one {"date", "text"} object per line (messages
    copied out of a tool that has no export, such as project threads)

Writes a JSON report: every user prompt (date, session, first 400 characters),
how often each skill was loaded (Claude Code sessions only), clusters of
near-duplicate prompts, largest first, and counts of signal phrases
("remind me", "lost track", "capture this", "don't"...). People who word
every request fresh produce few clusters; the signal counts still show the
repeats. It only reads; it never
sends anything anywhere. Read the clusters yourself: a script can find
repeated wording, not repeated intent.

Usage:
    python3 harvest_prompts.py PATH [PATH ...] [--since 2026-09-01]
        [--threshold 0.45] [--min-size 3] --out prompts.json
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

WORD = re.compile(r"[a-z0-9']+")
SKILL_LOAD = re.compile(r"^Base directory for this skill: \S*/skills/([\w.-]+)")
SIGNALS = {
    "reminder": r"\bremind me\b|\bremind about\b|\bset a reminder\b",
    "lost track": r"lost track|losing track|can't find|cant find|where (was|is) (that|the)|did we already|what have i missed",
    "status check": r"next steps|are we done|still open|what's left|whats left",
    "capture an idea": r"\bcapture\b|\bcapturing\b|\blog(ging)? it\b|\bnote for\b|\bidea\b",
    "review material": r"\bhandover\b|\bzip\b|review (this|the|my)|tell me if/how|how you'd incorporate",
    "correction": r"\bdon't\b|\bdo not\b|\bnever\b|\bstop\b|\bwrong\b|\bnot right\b|\bagain\b",
    "names": r"\bnames?\b|\brename\b|\bnaming\b|suggestions",
    "should i": r"\bshould (i|we)\b|\bwdyt\b|what do you (think|make)",
}
SKIP_PREFIXES = ("Base directory for this skill:", "<system-reminder", "<command-", "<local-command", "<session-context",
                 "<wake", "<task-notification", "Caveat:")


def text_of(content) -> str:
    """User-typed text from a message content field; ignores tool results."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(parts)
    return ""


def from_jsonl(path: Path):
    for line in path.open(encoding="utf-8", errors="replace"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "text" in d and "type" not in d:  # generic {"date", "text"} line
            yield d.get("date", ""), d.get("session", path.stem), d.get("text", "")
            continue
        if d.get("type") != "user" or d.get("isSidechain"):
            continue
        msg = d.get("message") or {}
        yield d.get("timestamp", ""), path.stem, text_of(msg.get("content"))


def from_export(path: Path):
    data = json.load(path.open(encoding="utf-8"))
    for conv in data if isinstance(data, list) else []:
        cid = conv.get("uuid") or conv.get("id") or conv.get("title", "")
        if "chat_messages" in conv:  # claude.ai export
            for m in conv["chat_messages"]:
                if m.get("sender") == "human":
                    yield m.get("created_at", ""), cid, m.get("text", "")
        elif "mapping" in conv:  # ChatGPT export
            for node in conv["mapping"].values():
                m = node.get("message") or {}
                if (m.get("author") or {}).get("role") == "user":
                    parts = (m.get("content") or {}).get("parts") or []
                    ts = m.get("create_time") or ""
                    yield str(ts), cid, " ".join(p for p in parts if isinstance(p, str))


def collect(paths: list[Path], skills_used: dict):
    for p in paths:
        files = [p] if p.is_file() else sorted(p.rglob("*.jsonl")) + sorted(p.rglob("conversations.json"))
        for f in files:
            gen = from_export(f) if f.name == "conversations.json" else from_jsonl(f)
            for ts, session, text in gen:
                text = (text or "").strip()
                m = SKILL_LOAD.match(text)
                if m:
                    skills_used[m.group(1)] = skills_used.get(m.group(1), 0) + 1
                if not text or text.startswith(SKIP_PREFIXES):
                    continue
                yield {"date": str(ts)[:10], "session": session, "text": text[:400]}


def tokens(text: str) -> set[str]:
    return set(WORD.findall(text.lower()[:300]))


def cluster(prompts, threshold: float):
    clusters: list[dict] = []
    for i, p in enumerate(prompts):
        t = tokens(p["text"])
        if len(t) < 3:
            continue
        for c in clusters:
            inter = len(t & c["tokens"])
            union = len(t | c["tokens"]) or 1
            if inter / union >= threshold:
                c["members"].append(i)
                break
        else:
            clusters.append({"tokens": t, "members": [i]})
    return clusters


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--since", default="", help="ISO date; drop prompts before it")
    ap.add_argument("--threshold", type=float, default=0.45, help="word-overlap needed to group")
    ap.add_argument("--min-size", type=int, default=3, help="smallest cluster to report")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    skills_used: dict = {}
    prompts = [p for p in collect(args.paths, skills_used) if not args.since or p["date"] >= args.since]
    seen, unique = set(), []
    for p in prompts:  # the same message copied into two sources counts once
        if p["text"] not in seen:
            seen.add(p["text"])
            unique.append(p)
    prompts = unique
    clusters = cluster(prompts, args.threshold)
    signals = {}
    for name, rx in SIGNALS.items():
        hits = [p for p in prompts if re.search(rx, p["text"].lower())]
        if hits:
            dates = sorted(h["date"] for h in hits if h["date"])
            signals[name] = {"count": len(hits), "first": dates[0] if dates else "", "last": dates[-1] if dates else "",
                             "examples": [h["text"][:160] for h in hits[:3]]}
    report = []
    for c in sorted(clusters, key=lambda c: -len(c["members"])):
        if len(c["members"]) < args.min_size:
            continue
        members = [prompts[i] for i in c["members"]]
        dates = sorted(m["date"] for m in members if m["date"])
        report.append({
            "count": len(members),
            "sessions": len({m["session"] for m in members}),
            "first": dates[0] if dates else "",
            "last": dates[-1] if dates else "",
            "examples": [m["text"][:200] for m in members[:3]],
        })
    args.out.write_text(json.dumps({"prompts": len(prompts), "skills_used": dict(sorted(skills_used.items(), key=lambda kv: -kv[1])), "clusters": report, "signals": signals, "all": prompts}, indent=1))
    print(f"{len(prompts)} prompts, {len(report)} repeated clusters of {args.min_size}+, "
          f"{len(signals)} signal types -> {args.out}")


if __name__ == "__main__":
    main()
