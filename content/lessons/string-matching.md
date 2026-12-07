---
slug: string-matching
title: "String matching"
topic: strings
kind: task
summary: "Find oat milk in the order notes by trying every start position. See why that naive scan can take O(nm) time, and when Python's in and str.find are enough."
goal: "Write the naive string-matching scan, explain its O(nm) worst case with an example, and use in, str.find and str.count correctly for everyday searches."
requires: [big-o-notation, arrays]
aliases: [naive-string-matching-scan]
tags: [strings, string-matching, searching]
related: [knuth-morris-pratt, rabin-karp, tries]
---
## Why you need it

> **Key idea:** **string matching** finds every place a short **pattern** occurs in a long **text**.

Baristas type notes on orders: "no foam, oat milk please; extra hot". The kitchen screen highlights
every mention of "oat milk", and the stock system counts how often it's asked for. Finding a
pattern in a text is one of the most common jobs in programming, in editors, search boxes, logs and
DNA tools. This chapter shows how it's done and when the simple way is too slow.

## The naive scan

> **Key idea:** try **every start position**, and compare letters until one differs.

Line the pattern up under the text at position 0 and compare letter by letter. If all m letters
match, record the position. Either way, slide the pattern one place to the right and try again:

```python
# naive.py
def find_all(text: str, pattern: str) -> list[int]:
    """Every index where pattern starts in text, trying each start in turn."""
    m = len(pattern)
    found = []
    for start in range(len(text) - m + 1):
        k = 0
        while k < m and text[start + k] == pattern[k]:
            k += 1
        if k == m:
            found.append(start)
    return found
```

```python
>>> from naive import find_all
>>> notes = "no foam, oat milk please; extra hot; oat milk latte for Ana"
>>> find_all(notes, "oat milk")
[9, 37]
>>> find_all("a cococoa please", "cocoa")
[4]
```

![The naive scan trying three start positions](images/naive-scan.svg)

On normal text, most starts fail at the first or second letter, so the scan is quick. At start 2,
though, it matched four letters before failing, and at start 4 it compares some of the same text
letters again. That re-reading is the weakness.

## The worst case

> **Key idea:** with n text letters and m pattern letters, the naive scan can make about **n × m** comparisons.

Make every start match almost all the way. Search a text of 100,000 a's for 499 a's followed by a
b: every start compares 499 letters before failing on the b, at about 100,000 starts. That's around
50 million comparisons, so the naive scan is **O(nm)** in the worst case:

```python
# race.py
import time

from naive import find_all

text = "a" * 100_000
pattern = "a" * 499 + "b"
for name, search in [("naive", find_all), ("str.find", lambda t, p: t.find(p))]:
    start = time.perf_counter()
    result = search(text, pattern)
    print(f"{name}: {result} in {time.perf_counter() - start:.4f} s")
```

`python race.py` prints:

```text
naive: [] in 0.9715 s
str.find: -1 in 0.0002 s
```

Texts like this aren't only made up: logs full of repeated characters and DNA with long repeats
come close. The next two lessons fix the worst case in Python code. `str.find` is written in C and
uses cleverer methods, so it's thousands of times faster here.

## In everyday Python

> **Key idea:** for one search in one string, use **`in`**, **`str.find`** or **`str.count`**.

| You want | Use | Gives |
|---|---|---|
| Is it there? | `pattern in text` | `True` or `False` |
| Where is the first one? | `text.find(pattern)` | an index, or `-1` |
| Where is the next one? | `text.find(pattern, start)` | searches from `start` |
| How many? | `text.count(pattern)` | count of **non-overlapping** matches |

```python
>>> notes = "no foam, oat milk please; extra hot; oat milk latte for Ana"
>>> "oat milk" in notes, notes.find("oat milk"), notes.count("oat milk")
(True, 9, 2)
>>> notes.find("soya")
-1
```

`str.index` works like `find` but raises `ValueError` instead of returning -1. Writing your own
matcher makes sense when you need what these methods don't give: many patterns at once, a stream of
text that arrives piece by piece, or a guaranteed worst case.

## Try it

`str.count` doesn't count overlapping matches: `"cococo".count("coco")` is 1, though "coco" starts
at both 0 and 2. Write `count_overlapping(text, pattern)` using `text.find(pattern, start)` in a
loop, moving `start` one past each match found.

Check your work: `count_overlapping("cococo", "coco")` is 2, and
`count_overlapping(notes, "oat milk")` is 2.

## Common mistakes

- **Treating `find`'s -1 as a position.** `text[-1]` is the last letter; check for -1 first.
- **Expecting `count` to include overlaps.** It skips past each match.
- **Looping to `len(text)` instead of `len(text) - m + 1`.** The pattern would run off the end.
- **Writing a matcher when `in` would do.** The built-ins are correct, fast and already tested.

## Recap

- String matching finds every position where a pattern occurs in a text.
- The naive scan tries every start and compares letters until one differs.
- Its worst case is O(nm), as with many a's and a pattern ending in b.
- `in`, `str.find` and `str.count` cover everyday searches and run in C.
- Custom matchers are for many patterns, streams or guaranteed worst cases.

**You now know how to find a word in a text, and when the simple way is slow.** Next, lesson 23.2
never re-reads a text letter, with the Knuth–Morris–Pratt algorithm.
