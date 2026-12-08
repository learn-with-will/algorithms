# Algorithms Course: Authoring Contract (guided format)

Every lesson and quiz question in this course follows this contract. Facts below were checked on
**2026-12-07** with **CPython 3.15.2** and **CPython 3.14.10** and **mypy 2.4.1**. Re-check a fact
before editing a lesson that states it, and update the date here.

## Truth above all

Every complexity bound, correctness claim, code example, output, timing and attribution must be
correct and checkable. If you can't verify something, leave it out: a shorter lesson beats one with a
single falsehood. High-risk claims:

- **Bounds:** say whether a bound is worst case, average, expected or amortized, and give them
  separately when they differ (quicksort, hash tables, Rabin–Karp, `list.append`).
- **Preconditions:** binary search needs sorted input; Dijkstra needs non-negative weights;
  counting and radix sort need small integer keys; topological sort needs a DAG.
- **Stability and space:** which sorts are stable, which are in place, and recursion-stack space.
- **Python facts** come from docs.python.org and a real run, never from memory.
- **History:** names and years only with a source (Kruskal 1956, Prim 1957 and Jarník 1930,
  Huffman 1952, Levenshtein 1965, Knuth–Morris–Pratt 1977, Rabin–Karp 1987). Use names, not
  pronouns, for real people; people in the café example are "they".
- **Complexity theory:** P vs NP is open; NP means "checkable in polynomial time", not "not
  polynomial"; the 0/1 knapsack table is pseudo-polynomial.

Sources: CLRS (4th ed., 2022), Sedgewick & Wayne (*Algorithms*, 4th ed.), Skiena (*The Algorithm
Design Manual*, 3rd ed.), and the Python documentation.

## Audience and format

- Beginners who can read a little Python. Every term is explained the first time it appears; a term
  taught later gets a pointer to its lesson ("lesson 20.3"). Math is plain text: O(n log n), 2^n, n!.
- Guided format of the shared course shell: `content/topics.json` (chapters with `track`), one
  Markdown file per lesson, `content/glossary.json`, `quiz/questions.json` (at least 8 per chapter),
  `content/legacy.json` (the 24 lessons of the old React app).
- **Generated files** come from `revamp/outline.json`, `revamp/quiz/<chapter>.json` and
  `revamp/glossary/<chapter>.json`; run `python revamp/build.py` after editing them. Old bite slugs
  are `aliases` in front matter and must match the outline (the build script checks).
- Front matter: `slug`, `title` (a noun; Fix-it titles name the symptom), `topic`, `kind`
  (`concept`, `task` shown as **Hands-on**, `build` shown as **Project**, `troubleshoot` shown as
  **Fix it**), `summary` and `goal` (≤160 characters, no escaped quotes), `requires` (≤4 slugs),
  `aliases`, `tags`, `related`.
- Sections: concept and task = `## Why you need it` … noun headings … (`## Try it` for every task)
  … `## Common mistakes` … `## Recap`; build = `What you'll build / Steps (**Step N.**) / Check your
  work / Solution / Recap`; troubleshoot = `What you see / Why it happens / How to fix it / Recap`.
- Each section opens with `> **Key idea:** … **bold words** …`; close with "**You now know …** Next,
  lesson X …". Try-it sections end with "Check your work:" and concrete values that were run.
- At most 4 images and 16 code blocks per lesson. Tables of ≤4 short columns so pages fit 375 px.

## Code rules

- Python 3.14+, standard library only, `mypy --strict` clean. Use PEP 695 `type` aliases and
  `X | None`. Money is integer cents; times are whole numbers or `"HH:MM"` strings.
- A code block's first line is the file name (`# dijkstra.py`), which becomes a file tab. Continue a
  file with `# dijkstra.py (continued)` (imports are not repeated); `(excerpt)` or `(sketch)` blocks
  are shown but not run. At most 25 lines per block.
- REPL blocks start with `>>>` and run as doctests with fresh globals, importing from the files.
- Output after "`python x.py` prints:" goes in a ```text block and is checked against a real run;
  timings match any number, but the numbers shown must come from a run on 3.15.
- No mutable default arguments; avoid `global` except where a lesson counts calls on purpose.

## Running example

**Corner Café**: the till and order log (L latte, T tea, C cake, S scone, M muffin), the kitchen
queue, the price list, the delivery map (`delivery_map.py`: café, ana, ben, cai, dee, eli, plus gus
and hal across the river), catering prep steps (`prep.py`), five branches linked by cables
(`branches.py`), loyalty tokens worth 1, 3 and 4, the back room's bookings, and the projects in
lessons 7.4, 15.1 and 24.3.

## Verification contract

- `revamp/tools/check.py` extracts every lesson's files (borrowing files from `requires:` lessons
  and their requires), runs them on every interpreter given (`--py` or `CHECK_PYTHONS`), runs REPL
  blocks as doctests, compares output blocks, repeats each run with a second `PYTHONHASHSEED`, and
  runs `mypy --strict` (`--mypy` or `CHECK_MYPY`).
- Each algorithm is cross-checked against a brute force or the standard library on random inputs;
  Try-it solutions are run too.
- Diagrams are generated by `revamp/tools/diagrams/chNN.py`; scripts compute what they draw and
  `assert` it matches the lesson. Alt text must not contain `[` or `]`.
- Check new pages at 375 px on the dev server before committing.

## Where volatile facts live

| Fact | Lessons |
|---|---|
| Python 3.14+ messages (unhashable key, RecursionError: Stack overflow) | 6.1, 7.2 |
| Recursion limit 1,000 by default | 4.3, 7.2, 7.3, 10.2, 20.1 |
| `heapq` max-heap functions public from 3.14 | 12.3 |
| Measured timings (each lesson's race script) | 2.1, 3.1, 5.2, 5.3, 6.1, 6.3, 9.3, 10.2, 10.3, 11.1, 11.2, 12.2, 13.4, 15.1, 18.1, 21.3, 22.2, 23.1, 23.2, 24.1, 24.2 |
| Call counts (fewest tokens: 2,550,408 plain, 86 memoized) | 20.1 |

Re-measure a timing when its lesson changes, and update the Status section of `revamp/PLAN.md`.
