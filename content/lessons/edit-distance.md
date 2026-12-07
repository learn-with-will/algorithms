---
slug: edit-distance
title: "Edit distance"
topic: dp-sequences
kind: task
summary: "How many typing fixes turn capucino into cappuccino? Fill a grid of edit distances and use it to suggest the menu item a customer meant."
goal: "Compute the Levenshtein edit distance with a DP grid in O(mn), read the edits from it, and use it to suggest the closest menu item."
requires: [longest-common-subsequence]
aliases: [edit-distance-levenshtein]
tags: [dynamic-programming, strings, spelling]
related: [longest-common-subsequence, string-matching]
---
## Why you need it

> **Key idea:** **edit distance** counts the fewest single-letter changes between two words.

Customers type their orders into the kiosk, and they don't always spell well: "capucino",
"machiato", "expresso". The kiosk should answer "Did you mean cappuccino?" To do that it needs a
measure of how far one word is from another. The usual one is the **edit distance**, also called
the **Levenshtein distance** (Vladimir Levenshtein, 1965), and it's computed with a grid like the
one in lesson 21.1.

## Three kinds of edit

> **Key idea:** each **insert**, **delete** or **replace** of one letter costs 1.

The edit distance from a to b is the fewest edits that turn a into b, where an edit inserts one
letter, deletes one letter, or replaces one letter with another. "capucino" → "cappuccino" takes 2:
insert a p, insert a c. "mocha" → "matcha" also takes 2: insert a after the m, then replace o with t.

## The grid

> **Key idea:** `d[i][j]` is the distance from **the first i letters of a** to **the first j letters of b**.

Look at the last letters, `a[i - 1]` and `b[j - 1]`. The last step of the cheapest edit is one of
three things:

- **Delete** `a[i - 1]`: cost `d[i - 1][j] + 1`.
- **Insert** `b[j - 1]`: cost `d[i][j - 1] + 1`.
- **Keep or replace**: cost `d[i - 1][j - 1]`, plus 1 if the letters differ.

Take the smallest. Row 0 and column 0 are the edges: turning i letters into nothing takes i deletes,
and building j letters from nothing takes j inserts:

```python
# edit.py
def edit_distance(a: str, b: str) -> int:
    """Fewest inserts, deletes and replacements that turn a into b."""
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        d[i][0] = i  # delete all of a[:i]
    for j in range(len(b) + 1):
        d[0][j] = j  # insert all of b[:j]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            same = a[i - 1] == b[j - 1]
            d[i][j] = min(
                d[i - 1][j] + 1,  # delete a[i - 1]
                d[i][j - 1] + 1,  # insert b[j - 1]
                d[i - 1][j - 1] + (0 if same else 1),  # keep or replace
            )
    return d[len(a)][len(b)]
```

```python
>>> from edit import edit_distance
>>> edit_distance("capucino", "cappuccino")
2
>>> edit_distance("mocha", "matcha")
2
>>> edit_distance("chia", "chai")
2
```

![The edit-distance grid from mocha to matcha](images/edit-distance-grid.svg)

Walking back from the corner shows the edits, like the LCS walk: a diagonal step with equal letters
keeps a letter, a diagonal step with different letters is a replacement, a step left is an insert,
and a step up is a delete. The grid is **O(mn)** in time and space. Since each row only reads the
row above, two rows are enough if you need the distance and not the edits.

## Did you mean…?

> **Key idea:** suggest the menu item with the **smallest** distance to what was typed.

```python
# edit.py (continued)
MENU = ["cappuccino", "latte", "macchiato", "mocha", "matcha latte", "espresso", "americano", "chai"]


def did_you_mean(word: str, menu: list[str]) -> str:
    return min(menu, key=lambda item: edit_distance(word, item))
```

```python
>>> from edit import MENU, did_you_mean
>>> [did_you_mean(w, MENU) for w in ["capucino", "machiato", "expresso", "late"]]
['cappuccino', 'macchiato', 'espresso', 'latte']
```

With a menu of k items, each suggestion costs O(k × m × n). For a café menu that's instant. Search
engines with millions of words use cleverer indexes, but the distance is the same idea.

## Try it

`did_you_mean("pizza", MENU)` still suggests something, though nobody typing "pizza" meant a coffee.
Write `suggest(word, menu, limit=2)` that returns the closest item only if its distance is at most
`limit`, and `None` otherwise.

Check your work: `suggest("capucino", MENU)` is `'cappuccino'`, and `suggest("pizza", MENU)` is
`None`, since the closest item, mocha, is 4 edits away.

## Common mistakes

- **Forgetting row 0 and column 0.** They aren't zeros: they count 0, 1, 2, … edits.
- **Counting a swap as one edit.** "chia" → "chai" is 2 in Levenshtein distance; a variant called
  Damerau–Levenshtein counts swapping two neighbouring letters as 1.
- **Comparing `a[i]` instead of `a[i - 1]`.** Row i is about the first i letters, ending at `a[i - 1]`.
- **Suggesting with no limit.** A nearest match always exists, even when it's nonsense.

## Recap

- Edit distance counts the fewest inserts, deletes and replacements between two strings.
- `d[i][j]` is the smallest of delete, insert, and keep or replace.
- The edges count i deletes and j inserts.
- The grid is O(mn); walking back shows the edits.
- The closest menu item by edit distance, within a limit, makes a "Did you mean…?".

**You now know how to measure how far apart two words are.** Next, lesson 21.3 looks for a rising
trend in a single sequence, the cake sales.
