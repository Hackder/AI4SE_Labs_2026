#!/usr/bin/env python3
"""Per-turn token and wall-time metrics from a Claude Code session JSONL log.

Usage:
  measure.py <path/to/session.jsonl>
  measure.py --session <session-id>
  measure.py --latest <workspace-cwd>
  ... [--questions 2,3,4,5]   # map question_id 1..N to those turn indices
  ... [--turns 5-8 --setup T2_rude]   # keep only turns 5..8, as question_id 1..N

Layout: ~/.claude/projects/<cwd, non-alphanumerics -> '-'>/<session-id>.jsonl,
subagents in <session-id>/subagents/agent-*.jsonl (+ agent-*.meta.json with toolUseId).
"""
import argparse, glob, json, os, re, sys
from datetime import datetime

PROJECTS = os.path.expanduser("~/.claude/projects")
SKIP_PREFIXES = ("<command-name>", "<local-command", "<bash-input>", "<bash-stdout>",
                 "<task-notification", "[Request interrupted")
TOKEN_KEYS = {"input": "input_tokens", "output": "output_tokens",
              "cache_read": "cache_read_input_tokens", "cache_creation": "cache_creation_input_tokens"}


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def load(path):
    with open(path) as f:
        return [json.loads(l) for l in f if l.strip()]


def prompt_text(e):
    """Return the prompt text if entry is a real human prompt, else None."""
    if e.get("type") != "user" or e.get("isSidechain") or e.get("isMeta") or e.get("isCompactSummary"):
        return None
    if (e.get("origin") or {}).get("kind", "human") != "human":
        return None
    c = e["message"]["content"]
    if isinstance(c, list):
        if any(b.get("type") == "tool_result" for b in c):
            return None
        c = " ".join(b.get("text", "") for b in c if b.get("type") == "text")
    return None if c.lstrip().startswith(SKIP_PREFIXES) else c


def usage_stats(entries):
    """Dedup assistant entries by message.id (one JSONL line per content block)."""
    calls, tools, models = {}, 0, set()
    for e in entries:
        if e.get("type") != "assistant":
            continue
        m = e["message"]
        if m.get("model") == "<synthetic>":
            continue
        key = m.get("id") or e.get("requestId") or e["uuid"]
        u = m.get("usage") or {}
        prev = calls.setdefault(key, {k: 0 for k in TOKEN_KEYS})
        for k, uk in TOKEN_KEYS.items():  # max: streamed blocks may carry partial counts
            prev[k] = max(prev[k], u.get(uk) or 0)
        tools += sum(1 for b in m.get("content", []) if b.get("type") == "tool_use")
        models.add(m.get("model"))
    tok = {k: sum(c[k] for c in calls.values()) for k in TOKEN_KEYS}
    tok["total"] = sum(tok.values())
    return {"api_calls": len(calls), "tool_calls": tools, "tokens": tok, "models": models}


def measure(path):
    entries = load(path)
    turns = []
    for e in entries:
        p = prompt_text(e)
        if p is not None:
            turns.append({"prompt": p, "start": e["timestamp"], "entries": [], "tool_ids": set()})
        elif turns and not e.get("isSidechain"):
            turns[-1]["entries"].append(e)
    for t in turns:
        for e in t["entries"]:
            if e.get("type") == "assistant":
                t["tool_ids"] |= {b["id"] for b in e["message"].get("content", []) if b.get("type") == "tool_use"}

    # Subagents: attribute by spawning tool_use id, else by start timestamp.
    subs = {i: [] for i in range(len(turns))}
    sub_dir = os.path.join(os.path.splitext(path)[0], "subagents")
    for sp in sorted(glob.glob(os.path.join(sub_dir, "*.jsonl"))):
        se = load(sp)
        if not se:
            continue
        meta_p = sp[:-len(".jsonl")] + ".meta.json"
        meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
        idx = next((i for i, t in enumerate(turns) if meta.get("toolUseId") in t["tool_ids"]), None)
        if idx is None:
            first = ts(next(e["timestamp"] for e in se if "timestamp" in e))
            idx = max((i for i, t in enumerate(turns) if ts(t["start"]) <= first), default=None)
        if idx is not None:
            subs[idx].append((os.path.basename(sp), meta.get("description"), se))

    out, all_models = [], set()
    for i, t in enumerate(turns):
        main = usage_stats(t["entries"])
        asst = [e["timestamp"] for e in t["entries"] if e.get("type") == "assistant"]
        end = asst[-1] if asst else None
        sub_list, sub_tok = [], {k: 0 for k in list(TOKEN_KEYS) + ["total"]}
        models = set(main["models"])
        for name, desc, se in subs[i]:
            s = usage_stats(se)
            models |= s["models"]
            for k in sub_tok:
                sub_tok[k] += s["tokens"][k]
            sub_list.append({"file": name, "description": desc, "api_calls": s["api_calls"],
                             "tool_calls": s["tool_calls"], "tokens": s["tokens"]})
        all_models |= models
        out.append({
            "turn": i + 1,
            "prompt": t["prompt"].strip().replace("\n", " ")[:80],
            "start": t["start"], "end": end,
            "wall_seconds": round((ts(end) - ts(t["start"])).total_seconds(), 1) if end else None,
            "api_calls": main["api_calls"], "tool_calls": main["tool_calls"],
            "tokens_main": main["tokens"],
            "subagents": sub_list, "tokens_subagents": sub_tok,
            "tokens": {k: main["tokens"][k] + sub_tok[k] for k in sub_tok},
            "models": sorted(m for m in models if m),
        })
    return {"session_id": os.path.basename(path)[:-len(".jsonl")], "models": sorted(m for m in all_models if m), "turns": out}


def find_session(sid):
    hits = glob.glob(os.path.join(PROJECTS, "*", sid + ".jsonl"))
    if not hits:
        sys.exit(f"session {sid} not found under {PROJECTS}")
    return hits[0]


def latest_for(cwd):
    d = os.path.join(PROJECTS, re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(os.path.expanduser(cwd))))
    files = glob.glob(os.path.join(d, "*.jsonl"))
    if not files:
        sys.exit(f"no sessions in {d}")
    return max(files, key=os.path.getmtime)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("path", nargs="?", help="session JSONL (use an absolute path: '-Users-...' parses as a flag)")
    g.add_argument("--session")
    g.add_argument("--latest", metavar="CWD")
    ap.add_argument("--questions", help="comma-separated turn indices for question_id 1..N")
    ap.add_argument("--turns", help="turn range A-B (or list): keep only these turns, as question_id 1..N")
    ap.add_argument("--setup", help="setup name stored in the output, e.g. T1_baseline")
    a = ap.parse_args()
    path = a.path or (find_session(a.session) if a.session else latest_for(a.latest))
    res = measure(path)
    if a.questions:
        qmap = {int(t): q for q, t in enumerate(a.questions.split(","), 1)}
        for t in res["turns"]:
            t["question_id"] = qmap.get(t["turn"])
    if a.turns:
        a_, _, b_ = a.turns.partition("-")
        keep = list(range(int(a_), int(b_) + 1)) if b_ else [int(x) for x in a.turns.split(",")]
        by_turn = {t["turn"]: t for t in res["turns"]}
        res["turns"] = [dict(by_turn[n], question_id=q) for q, n in enumerate(keep, 1)]
    if a.setup:
        res = {"setup": a.setup, **res}
    json.dump(res, sys.stdout, indent=2)
    print()
