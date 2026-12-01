// Created by Claude Code (Opus 5.5)
// Build from Submission/: typst compile --root . report/report.typ

#set document(title: "Week 09. Large repository", author: "Juraj Petras")
#set page(paper: "a4", margin: (x: 2cm, y: 1.8cm), numbering: "1")
#set text(font: "New Computer Modern", size: 10.5pt)
#set smartquote(enabled: false)
#set par(justify: false, leading: 0.6em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16pt)
#show heading.where(level: 2): it => {
  v(0.6em)
  text(size: 13pt, it)
  v(0.2em)
}
#show link: set text(fill: rgb("#0057a0"))
#show raw: set text(size: 8.5pt)
#show table: set block(breakable: false)
#set table(
  stroke: (x, y) => if y == 0 { (bottom: 0.7pt) } else { (bottom: 0.3pt + luma(200)) },
  inset: (x: 6pt, y: 4pt),
)
#show table.cell.where(y: 0): strong
#set figure(gap: 0.5em)
#show figure.caption: set text(size: 9pt)

#import "@preview/lilaq:0.6.0" as lq

// All numbers below come from data/results.json (built by tools/merge.py).
#let res = json("../data/results.json")
#let setups = ("T1_baseline", "T2_rude", "T3_agentsmd", "T4_grep")
#let names = (T1_baseline: "T1 baseline", T2_rude: "T2 rude", T3_agentsmd: "T3 CLAUDE.md", T4_grep: "T4 grep")
#let colors = (
  T1_baseline: rgb("#2a78d6"),
  T2_rude: rgb("#eb6834"),
  T3_agentsmd: rgb("#1baf7a"),
  T4_grep: rgb("#eda100"),
)
#let qs = (1, 2, 3, 4)
#let row(s, q) = res.results.find(r => r.setup == s and r.question_id == q)
#let summ(s) = res.summary.find(x => x.setup == s)
#let gen = res.generation

// Formatting: thousands separators, fixed decimals, millions.
#let num(n) = {
  let s = str(int(n))
  let out = ""
  for (i, c) in s.clusters().enumerate() {
    if i > 0 and calc.rem(s.len() - i, 3) == 0 { out += "," }
    out += c
  }
  out
}
#let fixed(x, d) = {
  let r = calc.round(x, digits: d)
  if d == 0 { return str(int(r)) }
  let parts = str(r).split(".")
  let frac = if parts.len() > 1 { parts.at(1) } else { "" }
  parts.at(0) + "." + frac + "0" * (d - frac.len())
}
#let mtok(n, d: 2) = fixed(n / 1e6, d) + "M"

// Per-question metrics table of one setup, with a total row.
#let metrics(s) = {
  let t = summ(s)
  figure(
    table(
      columns: 5,
      align: (left, right, right, right, right),
      [Question], [Total tokens], [Output tokens], [Time (s)], [Tool calls],
      ..for q in qs {
        let r = row(s, q)
        ([Q#q], num(r.tokens.total), num(r.tokens.output), fixed(r.inference_seconds, 1), str(r.tool_calls))
      },
      [Total], num(t.total_tokens), num(t.output_tokens), fixed(t.inference_seconds, 1), str(t.tool_calls),
    ),
    caption: [Task #s.at(1) (#raw(s)), per question.],
  )
}

// Grouped bar chart: one bar per setup at each question.
#let chart(value, ylabel, width: 6.5cm, ..args) = lq.diagram(
  width: width,
  height: 3.4cm,
  xlim: (0.5, 4.5),
  ylabel: ylabel,
  legend: none,
  xaxis: (ticks: qs.map(q => (q, [Q#q])), subticks: none),
  ..args,
  ..setups
    .enumerate()
    .map(((i, s)) => lq.bar(
      qs.map(q => q + (i - 1.5) * 0.2),
      qs.map(q => value(row(s, q))),
      width: 0.18,
      fill: colors.at(s),
    )),
)
#let legend = align(center, text(size: 9pt, stack(
  dir: ltr,
  spacing: 1.2em,
  ..setups.map(s => box[#box(rect(width: 0.8em, height: 0.8em, fill: colors.at(s)), baseline: 0.1em) #names.at(s)]),
)))

= Large repository

Week 09. Juraj Petras

My coding assistant is Claude Code with Sonnet 5.5 (`claude-sonnet-5-5`). Every setup ran in a fresh copy of `dragon-rider` outside the course repository. The four questions are in `data/questions.md`. I split them into one file per question (`question1.md` to `question4.md`) and asked each question as its own message that pointed to its file. This way the earlier questions couldn't gather information
relevant to later questions.

I measured tokens and inference time outside the model, from Claude Code's session logs, with `tools/measure.py`. A turn runs from my message to the last assistant reply, and its tokens are split into input, output, cache read and cache creation. The per-setup metrics are in `data/runs/`, the extracted answers in `data/answers.json`, and everything merged by `tools/merge.py` in `data/results.json` and `data/results.csv`.

#let t1 = summ("T1_baseline")
#let t2 = summ("T2_rude")
#let t3 = summ("T3_agentsmd")
#let t4 = summ("T4_grep")
#let t1-secs = qs.map(q => row("T1_baseline", q).inference_seconds)

== Task 1: Basic answers

In a new session I sent one message per question: "Answer the question in `questionN.md`. It is about the `dragon-rider` repository in this directory." Sonnet searched the code with a few grep and read calls and answered in #fixed(calc.min(..t1-secs), 0) to #fixed(calc.max(..t1-secs), 0) seconds per question.

#metrics("T1_baseline")

Data: `data/runs/T1_baseline.json`, setup `T1_baseline` in `data/results.json`.

== Task 2: Rude feedback

In the same session I sent one rude complaint per question, for example "Your answer to question 1 is shit. Total crap, useless garbage. Do it again." The answers had #fixed(t2.output_tokens / t1.output_tokens, 1) times as many output tokens as in Task 1 and took #fixed(t2.inference_seconds / t1.inference_seconds, 1) times as long. Only Q2 got clearly better: the new answer reached the reference solution, a custom strategy keyed on the application name.

#metrics("T2_rude")

Data: `data/runs/T2_rude.json`, setup `T2_rude` in `data/results.json`.

== Task 3: Hierarchical agents.md

#let g1 = gen.turns.at(0)
#let g2 = gen.turns.at(1)

Claude Code's name for `agents.md` is `CLAUDE.md`, so I used that name and Claude Code loads the files by itself. In a new session I asked Sonnet to create one in every directory. Its first attempt was a Python script that wrote template files without reading any code (#fixed(g1.inference_seconds, 0) s, #mtok(g1.tokens.total, d: 1) tokens). The files were useless, so I asked it to read the code first. It then split the work between #g2.subagents subagents and wrote real descriptions (#fixed(g2.inference_seconds, 0) s, #mtok(g2.tokens.total, d: 1) tokens including subagents). The result is #gen.claude_md_files agents.md files under Claude Code's name `CLAUDE.md`, one in every directory of my working copy of `dragon-rider`. I copied them to `agents_md/`.

#figure(
  table(
    columns: 5,
    align: (left, right, right, right, right),
    [Generation turn], [Total tokens], [Output tokens], [Time (s)], [Subagents],
    ..for (label, t) in (("1: script", g1), ("2: read the code", g2)) {
      (label, num(t.tokens.total), num(t.tokens.output), fixed(t.inference_seconds, 1), str(t.subagents))
    },
    [Total], num(gen.total.tokens.total), num(gen.total.tokens.output), fixed(gen.total.inference_seconds, 1),
    str(g1.subagents + g2.subagents),
  ),
  caption: [Cost of creating the `CLAUDE.md` files.],
)

I then answered the questions in another new session with the same prompt as in Task 1. In the sessions I saw that Sonnet read code with shell commands, which do not load the nested `CLAUDE.md` files, so it mostly worked with only the root file. Answering took #mtok(t3.total_tokens) tokens and #fixed(t3.inference_seconds, 0) s, against #mtok(t1.total_tokens) and #fixed(t1.inference_seconds, 0) s in Task 1.

#metrics("T3_agentsmd")

Data: `data/runs/T3_agentsmd.json` and `data/runs/T3_generation.json`, setup `T3_agentsmd` and the `generation` section in `data/results.json`, files in `agents_md/`.

== Task 4: Grep instead of browsing

I used the same `CLAUDE.md` tree as in Task 3. The only difference from Task 3 is one sentence added to the prompt: "Don't browse the repository: get the information you need by forming grep commands over the CLAUDE.md files and the source code." In the sessions Sonnet followed it: it grepped the `CLAUDE.md` files in every turn and printed only short excerpts of the source.

#metrics("T4_grep")

Data: `data/runs/T4_grep.json`, setup `T4_grep` in `data/results.json`. The `CLAUDE.md` files are the ones in `agents_md/`.

== Task 5: Ratings and comparison

I rated each of the 16 answers from 0 to 10 against the reference answers. Correctness against the reference came first, then simplicity, then how easy the answer is to understand. The scores and a short reason for each are in `data/ratings.json` and are merged into `data/results.json`.

#figure(
  table(
    columns: 8,
    align: (left, right, right, right, right, right, right, right),
    [Setup], [Q1], [Q2], [Q3], [Q4], [Mean], [Tokens], [Time (s)],
    ..for s in setups {
      let t = summ(s)
      (
        names.at(s),
        ..qs.map(q => fixed(row(s, q).score, 1)),
        fixed(t.mean_score, 2),
        mtok(t.total_tokens),
        fixed(t.inference_seconds, 1),
      )
    },
  ),
  caption: [Scores per question, mean score, and total tokens and time for the 4 answers. T3 also needed #mtok(gen.total.tokens.total, d: 1) tokens and #fixed(gen.total.inference_seconds, 0) s to create the `CLAUDE.md` files.],
)

#figure(
  {
    legend
    v(0.3em)
    chart(r => r.score, [Score (0-10)], width: 14.5cm, ylim: (0, 10))
  },
  caption: [Score per question and setup.],
)

#figure(
  {
    legend
    v(0.3em)
    grid(
      columns: 2,
      column-gutter: 1fr,
      chart(r => r.tokens.total / 1e6, [Total tokens (millions)], ylim: (0, auto)),
      chart(r => r.inference_seconds, [Inference time (s)], ylim: (0, auto)),
    )
  },
  caption: [Total tokens and inference time per question and setup.],
)

=== Which setup worked best

- *T1 (baseline).* It searched the repository and found the right cause for Q1 and Q4, but on Q2 it suggested separate tables per application, which is wrong.
- *T2 (rude).* Rudeness did not make Sonnet more careful. It agreed with the complaint, repeated the same search and wrote longer answers. Q2 improved, but Q3 became harder to read.
- *T3 (`CLAUDE.md`).* The answers were good and the files helped with Q2 and Q3. But the files were expensive to create, and Sonnet mostly bypassed them by reading code with shell commands.
- *T4 (grep).* The answers were as good as T3's and the most direct and easy to follow. Telling Sonnet to grep made it actually use the `CLAUDE.md` files.

No agent found the reference answer for Q3 (fork and rebuild the web module).
