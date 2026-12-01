# Data files

Setups: `T1_baseline`, `T2_rude`, `T3_agentsmd`, `T4_grep`. Question ids 1-4 follow `questions.md`.

## `questions.md`
The 4 questions from `../../data/questions.csv`, converted from HTML to markdown by `tools/questions_to_md.py`. For the sessions, each question was split into its own file (`question1.md`..`question4.md`) and Claude Code was pointed at one file per message.

## `runs/<setup>.json`: metrics, one file per setup
Made by `tools/measure.py --session <id> (or --latest <cwd>) --turns <A-B> --setup <setup> > runs/<setup>.json` from Claude Code's session JSONL log; only the listed turns are kept and numbered as question_id 1..N (T1 and T2 share one session: turns 1-4 and 5-8). Tokens and times are measured outside the model.
```json
{"setup": "T2_rude", "session_id": "<uuid>", "models": ["claude-sonnet-..."],
 "turns": [{"turn": 2, "question_id": 1, "prompt": "first 80 chars",
            "start": "ISO", "end": "ISO", "wall_seconds": 41.2,
            "api_calls": 7, "tool_calls": 9,
            "tokens_main": {...}, "subagents": [...], "tokens_subagents": {...},
            "tokens": {"input": 0, "output": 0, "cache_read": 0, "cache_creation": 0, "total": 0},
            "models": ["..."]}]}
```
- `tokens` = main thread + subagents. API calls are deduplicated by `message.id`.
- `wall_seconds` runs from the user prompt to the last assistant entry of that turn. It includes tool runtime and any time spent waiting on a permission prompt.
- Turns that are not a question (for example the T3 agents.md generation) have no `question_id`.

## `answers.json`: extracted answers
```json
[{"setup": "T1_baseline", "question_id": 1, "answer_md": "..."}]
```
The final assistant text of each question turn (the text after the turn's last tool call), taken from the Claude Code session logs (not part of the submission).

## `ratings.json`: manual ratings (Task 5)
```json
[{"setup": "T1_baseline", "question_id": 1, "score": 6.5, "reason": "..."}]
```
Each answer is scored 0-10 against the reference screenshots in `../../data/answers/`: correctness first, then simplicity, then ease of understanding.

## `results.json` / `results.csv`: merged
Made by `tools/merge.py`. One row per (setup, question_id), joining the answer text (`answers.json`), the metrics (`runs/`) and the rating (`ratings.json`).
```json
{"results": [{"setup": "T4_grep", "question_id": 1, "model": "claude-sonnet-5-5",
              "inference_seconds": 14.8, "api_calls": 5, "tool_calls": 4,
              "tokens": {"input": 0, "output": 0, "cache_read": 0, "cache_creation": 0, "total": 0},
              "tokens_subagents": 0, "score": 8.0, "reason": "...", "answer_md": "..."}],
 "summary": [{"setup": "...", "mean_score": 0, "total_tokens": 0, "output_tokens": 0,
              "inference_seconds": 0, "tool_calls": 0}],
 "generation": {"setup": "T3_agentsmd", "turns": [...], "claude_md_files": 553, "total": {"inference_seconds": 0, "tokens": {...}}}}
```
`generation` is the one-off cost of creating the CLAUDE.md files in Task 3 (from `runs/T3_generation.json`; `claude_md_files` counts the files in `../agents_md/`). `report/report.typ` reads this file for all its tables, charts and numbers. `results.csv` has the same rows with the token fields flattened to `tokens_<kind>`; it has no summary or generation part.
