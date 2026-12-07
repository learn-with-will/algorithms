---
slug: knuth-morris-pratt
title: "Knuth–Morris–Pratt"
topic: strings
kind: task
summary: "Never re-read a text letter: after a mismatch, the prefix function says how much of the pattern still matches. Build it, trace it, and search in O(n + m)."
goal: "Build the prefix function (π array) of a pattern, trace it on an example, and use it for Knuth–Morris–Pratt string search in O(n + m) time."
requires: [string-matching]
aliases: [kmp-prefix-function-pi-array, kmp-search-linear-time-matching]
tags: [strings, string-matching, kmp, prefix-function]
related: [string-matching, rabin-karp]
---
## Why you need it

> **Key idea:** after a mismatch, the letters you just matched **tell you** where the next match could start.

The naive scan (lesson 23.1) throws away what it learned. Looking for "cocoa" in "a cococoa please",
it matches "coco" at index 2, fails on the next letter, slides one place, and reads those letters
again. But it already knows the text there is "coco", and "coco" ends with "co", which is how the
pattern starts. The **Knuth–Morris–Pratt** algorithm (KMP; Donald Knuth, James Morris and Vaughan
Pratt, published together in 1977) uses that to read every text letter once.

## Borders and the prefix function

> **Key idea:** `pi[i]` is the length of the longest **border** of the pattern's first i + 1 letters.

A **border** of a string is a piece that is both a proper prefix (not the whole string) and a
suffix. "coco" has the border "co": it starts and ends with "co". "cocoa" has no border.

The **prefix function**, often written π (pi), stores for each position i the length of the longest
border of `pattern[:i + 1]`:

![The prefix function of cocoa](images/prefix-function.svg)

| i | pattern[:i + 1] | longest border | pi[i] |
|---|---|---|---|
| 0 | c | (none) | 0 |
| 1 | co | (none) | 0 |
| 2 | coc | c | 1 |
| 3 | coco | co | 2 |
| 4 | cocoa | (none) | 0 |

## Building it

> **Key idea:** extend the previous border by one letter if you can; if not, **fall back** to a shorter border and try again.

The pattern is matched against itself. `k` is the length of the current border. When the next letter
matches `pattern[k]`, the border grows by one. When it doesn't, the next shorter border to try is
`pi[k - 1]`, the longest border of the border:

```python
# kmp.py
def prefix_function(pattern: str) -> list[int]:
    """pi[i]: length of the longest proper prefix of pattern[:i + 1] that is also its suffix."""
    pi = [0] * len(pattern)
    k = 0
    for i in range(1, len(pattern)):
        while k > 0 and pattern[i] != pattern[k]:
            k = pi[k - 1]  # fall back to the next shorter border
        if pattern[i] == pattern[k]:
            k += 1
        pi[i] = k
    return pi
```

```python
>>> from kmp import prefix_function
>>> prefix_function("cocoa")
[0, 0, 1, 2, 0]
>>> prefix_function("aabaaab")
[0, 1, 0, 1, 2, 2, 3]
```

In "aabaaab", at i = 5 the border "aa" can't grow to "aab" (the next letter is a, not b), so it
falls back to "a", which does grow to "aa": pi[5] is 2.

## Searching

> **Key idea:** run the same loop over the **text**: `k` counts pattern letters matched so far, and **never** moves back in the text.

The search is the same idea with the text in place of the pattern. On a mismatch, `k` drops to
`pi[k - 1]`: the pattern slides right, but the letters of the border are already known to match,
so they aren't compared again. On a full match, record it and fall back the same way, to catch
overlapping matches:

```python
# kmp.py (continued)


def kmp_find_all(text: str, pattern: str) -> list[int]:
    """Every start of pattern in text, reading each text letter once."""
    pi = prefix_function(pattern)
    found, k = [], 0  # k: how many pattern letters match so far
    for i, ch in enumerate(text):
        while k > 0 and ch != pattern[k]:
            k = pi[k - 1]
        if ch == pattern[k]:
            k += 1
        if k == len(pattern):
            found.append(i - k + 1)
            k = pi[k - 1]
    return found
```

![The KMP shift after a mismatch](images/kmp-shift.svg)

```python
>>> from kmp import kmp_find_all
>>> kmp_find_all("a cococoa please", "cocoa")
[4]
>>> kmp_find_all("cococo", "coco")
[0, 2]
```

Why is it **O(n + m)** when there's a loop inside a loop? `k` goes up by at most 1 per text letter,
so at most n times in total. Each step of the `while` loop lowers `k`, and it can't go below 0, so
the `while` loop runs at most n times **in total**, not per letter. Building `pi` is O(m) for the
same reason.

## The race

> **Key idea:** on the worst case from lesson 23.1, KMP is **about 180 times** faster than the naive scan.

```python
# kmp_race.py
import time

from kmp import kmp_find_all
from naive import find_all

text = "a" * 100_000
pattern = "a" * 499 + "b"
for search in (find_all, kmp_find_all):
    start = time.perf_counter()
    result = search(text, pattern)
    print(f"{search.__name__}: {result} in {time.perf_counter() - start:.4f} s")
```

`python kmp_race.py` prints:

```text
find_all: [] in 0.9715 s
kmp_find_all: [] in 0.0053 s
```

`str.find` is faster still, because it's written in C. KMP's strength is its guarantee: every text
letter is read once, in order, so it also works on text that arrives a piece at a time.

## Try it

The prefix function has a neat second use. A string like "cococo" is "co" repeated, and the length
of the shortest repeating piece is `len(s) - pi[-1]`, if that divides `len(s)`; otherwise the
string doesn't repeat. Write `period(s)` that returns that length, or `len(s)` when there's no
repeat.

Check your work: `period("cococo")` is 2, `period("abcabcabc")` is 3, and `period("cocoa")` is 5.

## Common mistakes

- **Letting a border be the whole string.** A border must be a **proper** prefix, or pi would always
  equal i + 1.
- **Using `if` instead of `while` when falling back.** One step back may not be enough.
- **Resetting `k` to 0 after a match.** Fall back to `pi[k - 1]`, or overlapping matches are lost.
- **Calling it quadratic because of the nested loop.** The `while` loop runs at most n times in total.

## Recap

- A border is a proper prefix that is also a suffix.
- `pi[i]` is the length of the longest border of the first i + 1 letters.
- On a mismatch, KMP falls back to `pi[k - 1]` and never re-reads the text.
- Building `pi` is O(m) and searching is O(n), so KMP is O(n + m).
- On the worst case, it beat the naive scan by about 180 times.

**You now know how to search text without ever looking back.** Next, lesson 23.3 compares fingerprints
of text windows instead of letters, with Rabin–Karp.
