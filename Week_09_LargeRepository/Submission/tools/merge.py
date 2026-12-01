#!/usr/bin/env python3
# Created by Claude Code (Opus 5.5)
"""Merge answers, metrics and ratings into data/results.json and data/results.csv.

Inputs (relative to Submission/): data/answers.json, data/ratings.json, data/runs/<setup>.json.
Usage (from Submission/): python3 tools/merge.py
"""
import csv, json, os

SUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(SUB, "data")
SETUPS = ["T1_baseline", "T2_rude", "T3_agentsmd", "T4_grep"]
TOKEN_KEYS = ["input", "output", "cache_read", "cache_creation", "total"]


def load(name):
    with open(os.path.join(DATA, name)) as f:
        return json.load(f)


def main():
    answers = {(a["setup"], a["question_id"]): a["answer_md"] for a in load("answers.json")}
    ratings = {(r["setup"], r["question_id"]): r for r in load("ratings.json")}
    rows = []
    for setup in SETUPS:
        run = load(f"runs/{setup}.json")
        for t in run["turns"]:
            q = t["question_id"]
            r = ratings[(setup, q)]
            rows.append({
                "setup": setup,
                "question_id": q,
                "model": ",".join(t["models"]),
                "inference_seconds": t["wall_seconds"],
                "api_calls": t["api_calls"],
                "tool_calls": t["tool_calls"],
                "tokens": t["tokens"],
                "tokens_subagents": t["tokens_subagents"]["total"],
                "score": r["score"],
                "reason": r["reason"],
                "answer_md": answers[(setup, q)],
            })

    gen = load("runs/T3_generation.json")
    generation = {
        "setup": "T3_agentsmd",
        "description": "Generation of the hierarchical CLAUDE.md files (Task 3), before answering.",
        "turns": [{
            "turn": t["turn"],
            "prompt": t["prompt"],
            "inference_seconds": t["wall_seconds"],
            "api_calls": t["api_calls"],
            "tool_calls": t["tool_calls"],
            "subagents": len(t.get("subagents", [])),
            "tokens": t["tokens"],
            "tokens_subagents": t["tokens_subagents"]["total"],
        } for t in gen["turns"]],
    }
    generation["claude_md_files"] = sum(
        "CLAUDE.md" in files for _, _, files in os.walk(os.path.join(SUB, "agents_md")))
    generation["total"] = {
        "inference_seconds": round(sum(t["inference_seconds"] for t in generation["turns"]), 1),
        "tokens": {k: sum(t["tokens"][k] for t in generation["turns"]) for k in TOKEN_KEYS},
    }

    summary = []
    for setup in SETUPS:
        sr = [r for r in rows if r["setup"] == setup]
        summary.append({
            "setup": setup,
            "mean_score": sum(r["score"] for r in sr) / len(sr),
            "total_tokens": sum(r["tokens"]["total"] for r in sr),
            "output_tokens": sum(r["tokens"]["output"] for r in sr),
            "inference_seconds": round(sum(r["inference_seconds"] for r in sr), 1),
            "tool_calls": sum(r["tool_calls"] for r in sr),
        })

    with open(os.path.join(DATA, "results.json"), "w") as f:
        json.dump({"results": rows, "summary": summary, "generation": generation},
                  f, indent=2, ensure_ascii=False)
        f.write("\n")

    cols = (["setup", "question_id", "model", "inference_seconds", "api_calls", "tool_calls"]
            + [f"tokens_{k}" for k in TOKEN_KEYS]
            + ["tokens_subagents", "score", "reason", "answer_md"])
    with open(os.path.join(DATA, "results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            flat = {k: v for k, v in r.items() if k != "tokens"}
            flat.update({f"tokens_{k}": r["tokens"][k] for k in TOKEN_KEYS})
            w.writerow(flat)

    for s in summary:
        print(s)
    print("generation", generation["total"])


if __name__ == "__main__":
    main()
