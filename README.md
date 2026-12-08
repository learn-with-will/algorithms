# Algorithms Learn

A self-paced, content-only course on algorithms and data structures in Python, built on the shared
[course-shell](https://github.com/learn-with-will/course-shell) in its **guided** format: three
tracks, 24 chapters and 73 lessons in a fixed learning order, from "what is an algorithm?" to
problems with no known fast algorithm. One running example, the Corner Café, grows through the
course: its till, kitchen queue, price list, delivery map and catering plans. Every code example
has been run on **CPython 3.14 and 3.15** and type-checked with `mypy --strict`.

**Live:** <https://learn-with-will.github.io/algorithms/>

## Tracks

| Track | Chapters | Lessons |
|---|---|---|
| Foundations (beginner) | 1–7: algorithms, running time, arrays, linked lists, stacks and queues, hash tables, recursion (with a project) | 21 |
| Searching, sorting and trees (intermediate) | 8–15: binary search, sorting, quicksort, sorting without comparisons, heaps, binary search trees, balanced trees, a project | 24 |
| Graphs and algorithm design (advanced) | 16–24: graphs, shortest paths, spanning trees, greedy algorithms, dynamic programming, backtracking, strings, hard problems, a final project | 28 |

## Course layout

```text
course.json                course metadata, tracks, lesson kinds, brand, home page copy
content/topics.json        the 24 chapters, in order, with their lessons (generated)
content/lessons/*.md       one lesson per file
content/images/*.svg       diagrams (arrays, trees, graphs, tables), made by scripts
content/legacy.json        old lesson URLs (the 24-lesson React app) → the new lessons (generated)
content/glossary.json      terms and where each is defined (generated)
quiz/questions.json        practice questions (generated)
revamp/                    outline.json, build.py, quiz and glossary sources, tools, the revamp plan
prompts/                   the authoring contract for this course
```

The 121 short lessons ("bites") of the previous version are listed as `aliases` in the new lessons,
so their URLs and learners' progress carry over.

## Working on the course

```bash
git clone https://github.com/learn-with-will/course-shell.git ../course-shell
cd ../course-shell
npm ci
npm run dev -- ../algorithms                  # live preview
npm run validate -- ../algorithms --strict    # the check the deploy runs
```

Node 22.18 or later is required. After editing `revamp/outline.json`, `revamp/quiz/*.json` or
`revamp/glossary/*.json`, run `python revamp/build.py` in this folder to regenerate the generated
files.

Diagrams are drawn by `revamp/tools/diagrams/chNN.py` (one script per chapter, using `strip.py`,
`graph.py` and `bintree.py`); run a script to redraw that chapter's images.

## Accuracy

Every code block is extracted from its lesson and run by `revamp/tools/check.py` on each Python
version given, with `mypy --strict`; REPL blocks run as doctests, and printed output in the lessons is
copied from those runs. Each algorithm is cross-checked against a brute-force or standard-library
version, and timings in the text were measured, not estimated. See
`prompts/algorithms-authoring-prompt.md`.
