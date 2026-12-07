---
slug: rabin-karp
title: "Rabin–Karp"
topic: strings
kind: task
summary: "Compare numbers, not letters: a rolling hash slides along the text in O(1) a step. Confirm hash hits, search many patterns at once, and pick the right tool."
goal: "Implement Rabin–Karp with a rolling hash, explain hash hits that aren't matches, search several patterns at once, and choose a string-matching method."
requires: [knuth-morris-pratt, hash-tables]
aliases: [rabin-karp-rolling-hash, string-matching-algorithm-selection]
tags: [strings, string-matching, hashing, rabin-karp]
related: [knuth-morris-pratt, hash-tables, string-matching]
---
## Why you need it

> **Key idea:** turn each window of text into a **number**, and compare numbers instead of letters.

The café's allergy check scans every order note for any of several four-letter words: "nuts",
"milk", "soya", "eggs". Running a separate search per word repeats the work. **Rabin–Karp** (Michael
Rabin and Richard Karp, 1987) turns each window of text into a number, a **hash** as in lesson 6.1,
and updates that number in O(1) as the window slides. One pass over the text can then check every
pattern of that length.

## Hashing a window

> **Key idea:** read the letters as digits of a number in **base 256**, kept small with **mod** a large prime.

Each character has a code, given by `ord`: `ord("m")` is 109. Treat a window of m characters as an
m-digit number in base 256, the way "427" is 4 × 100 + 2 × 10 + 7. Those numbers get huge, so keep
only the remainder after dividing by a large prime, 1,000,000,007. Equal windows always get equal
hashes. Different windows **usually** get different hashes, but not always.

## Rolling the hash

> **Key idea:** to slide one letter: **remove** the first letter's part, **shift** up one place, **add** the new letter.

Computing each window's hash from scratch costs O(m). But the next window shares m − 1 letters with
this one. Subtract the first letter times its place value, `high` = 256^(m − 1); multiply by 256 to
shift every letter up a place; add the new letter. That's O(1) per step:

![A rolling hash sliding one letter](images/rolling-hash.svg)

```python
# rk.py
BASE, MOD = 256, 1_000_000_007


def rabin_karp(text: str, pattern: str) -> list[int]:
    """Slide a window, updating its hash in O(1); compare letters only on a hash hit."""
    m = len(pattern)
    if m > len(text):
        return []
    high = pow(BASE, m - 1, MOD)  # weight of the window's first letter
    target = window = 0
    for i in range(m):
        target = (target * BASE + ord(pattern[i])) % MOD
        window = (window * BASE + ord(text[i])) % MOD
    found = []
    for start in range(len(text) - m + 1):
        if window == target and text[start:start + m] == pattern:
            found.append(start)
        if start + m < len(text):  # roll: drop text[start], add text[start + m]
            window = ((window - ord(text[start]) * high) * BASE + ord(text[start + m])) % MOD
    return found
```

```python
>>> from rk import rabin_karp
>>> notes = "no foam, oat milk please; extra hot; oat milk latte for Ana"
>>> rabin_karp(notes, "oat milk")
[9, 37]
>>> rabin_karp("cococo", "coco")
[0, 2]
```

`pow(BASE, m - 1, MOD)` computes the power with the remainder taken along the way, so it never
builds a giant number. Python's `%` always returns a non-negative result here, even after the
subtraction.

## Hash hits that aren't matches

> **Key idea:** equal hashes mean **maybe**; always **compare the letters** before reporting a match.

Many different windows share each remainder, so two different windows can have the same hash. Such a
**spurious hit** is rare with a large prime, but it happens, so the code compares
`text[start:start + m] == pattern` before recording a match. That check costs O(m) and runs only on
hash hits.

With few hits, Rabin–Karp takes **O(n + m)** expected time. Its worst case is still **O(nm)**: if
nearly every window is a real match, as when searching "aaa" in a long run of a's, every hit needs
the letter check. KMP doesn't have that weakness, but Rabin–Karp has one trick KMP lacks.

## Many patterns at once

> **Key idea:** put the hashes of all patterns of one length in a **dict**; one rolling pass checks them all.

For the allergy check, hash each of the k four-letter words and store them in a dict from hash to
words. Then roll a single four-letter window along the note, and look its hash up in the dict. The
cost is O(n) for the pass plus the letter checks on hits, rather than k separate searches.

| Situation | Use |
|---|---|
| One pattern, one string, everyday code | `in`, `str.find` |
| Worst case must be linear, or text arrives in a stream | KMP |
| Many patterns of the same length | Rabin–Karp with a dict of hashes |
| Many patterns of different lengths | Aho–Corasick (KMP for many patterns; beyond this course) |
| Many lookups by prefix, like autocomplete | a trie (lesson 23.4) |
| Patterns with wildcards or alternatives | the `re` module |

## Try it

Write `find_any(text, words)` for words that all have the same length: compute the hash of each word
into a dict from hash to a list of words, roll one window along the text, and for each hit compare
the letters with every word stored under that hash. Return `(start, word)` pairs.

Check your work: `find_any("oat milk, no nuts, soya ok", ["nuts", "milk", "soya", "eggs"])` returns
`[(4, 'milk'), (13, 'nuts'), (19, 'soya')]`.

## Common mistakes

- **Trusting a hash hit without comparing letters.** Different windows can share a hash.
- **Recomputing every window's hash from scratch.** That's the naive scan with extra steps, O(nm).
- **Using a small or non-prime modulus.** Spurious hits become common.
- **Using Python's `hash()`.** It can't be rolled, and it's randomised between runs for strings.

## Recap

- Rabin–Karp compares the hashes of text windows with the pattern's hash.
- A rolling hash updates the window's hash in O(1) per step.
- Equal hashes must be confirmed by comparing letters.
- Expected time is O(n + m); the worst case is O(nm).
- A dict of hashes checks many same-length patterns in one pass.

**You now know three ways to search text, and which to reach for.** Next, lesson 23.4 builds the
kiosk's autocomplete with a tree of letters, a trie.
