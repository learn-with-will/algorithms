---
slug: longest-common-subsequence
title: "Longest common subsequence"
topic: dp-sequences
kind: task
summary: "Find what two customers' order histories share, in the same order. Fill an m × n grid of answers, then walk back from the corner to read the shared orders."
goal: "Define a subsequence, fill the longest common subsequence grid in O(mn), and walk back through it to rebuild one longest common subsequence."
requires: [knapsack]
aliases: [longest-common-subsequence-lcs]
tags: [dynamic-programming, strings, sequences]
related: [edit-distance, longest-increasing-subsequence, tabulation]
---
## Why you need it

> **Key idea:** comparing two **sequences** is a DP problem on a **grid**: one axis for each sequence.

Ana and Ben are regulars. The till logs each of their orders as a letter, as in lesson 19.3: L for
latte, T for tea, C for cake, S for scone, M for muffin. The café wants to know how similar their
habits are: what they ordered in the same order, even with other orders in between. That's the
**longest common subsequence** (LCS), and the same grid technique powers `diff`, file comparison
and DNA alignment.

## Subsequences

> **Key idea:** a **subsequence** keeps items **in order** but may **skip** some.

A **subsequence** of a sequence is what's left after deleting some items, without reordering the
rest. "LCM" is a subsequence of "LTCLSMT" (keep the 1st, 3rd and 6th letters). "CL" is too. "ML"
isn't: M comes after the last L. A **substring** is stricter, with no gaps allowed, so "LCM" is a
subsequence but not a substring.

Ana's week is `"LTCLSMT"` and Ben's is `"TLCSLM"`. A string of length m has 2^m subsequences, so
checking every subsequence of one against the other is hopeless for long histories. A grid does it
in O(mn).

## The grid

> **Key idea:** `table[i][j]` is the LCS length of **the first i items of a** and **the first j of b**.

Compare the last items of the two prefixes, `a[i - 1]` and `b[j - 1]`:

- **They match.** Use the match: the answer is `table[i - 1][j - 1] + 1`, the diagonal plus one.
- **They differ.** At least one of them isn't in the LCS. Drop one or the other, and keep the
  better: `max(table[i - 1][j], table[i][j - 1])`.

Row 0 and column 0 are empty prefixes, with an LCS of 0. Every cell reads only cells above it, to
its left, or diagonally up-left, so filling row by row works:

```python
# lcs.py
def lcs_table(a: str, b: str) -> list[list[int]]:
    """table[i][j]: length of the longest common subsequence of a[:i] and b[:j]."""
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1  # same item: extend the diagonal
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])  # drop one item
    return table
```

The grid has (m + 1) × (n + 1) cells, each filled in O(1), so it takes **O(mn)** time and space.

## Walking back

> **Key idea:** from the bottom-right corner, a **match** means "take it and go diagonal"; otherwise step to the **larger** neighbour.

The corner holds the length. To get the letters, retrace how each cell got its value, as with the
tokens in lesson 20.2:

```python
# lcs.py (continued)


def lcs(a: str, b: str) -> str:
    """Walk back from the bottom-right corner to read the subsequence itself."""
    table = lcs_table(a, b)
    i, j, out = len(a), len(b), []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i, j = i - 1, j - 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))
```

```python
>>> from lcs import lcs, lcs_table
>>> lcs_table("LTCLSMT", "TLCSLM")[7][6]
4
>>> lcs("LTCLSMT", "TLCSLM")
'LCLM'
```

![The LCS grid for Ana's and Ben's weeks](images/lcs-grid.svg)

The walk collects letters from the end, so they're reversed at the end. There can be more than one
longest common subsequence: "LCSM" also has length 4. The walk returns one of them, and which one
depends on how it breaks ties.

## Try it

The shortest string that contains both weeks as subsequences is useful for merging two logs. Its
length is the total of both lengths minus the LCS length, because the shared orders only need to
appear once. Write `merged_length(a, b)` using `lcs_table`.

Check your work: `merged_length("LTCLSMT", "TLCSLM")` is 9.

## Common mistakes

- **Confusing subsequences with substrings.** A subsequence may skip items; a substring may not.
- **Off-by-one indexing.** Cell `[i][j]` compares `a[i - 1]` and `b[j - 1]`; row and column 0 are
  the empty prefixes.
- **Forgetting to reverse.** The walk back finds the letters last to first.
- **Expecting a single answer.** Several subsequences can tie for longest.

## Recap

- A subsequence keeps order but may skip items.
- `table[i][j]` is the LCS length of the first i items of a and the first j of b.
- A match extends the diagonal; otherwise take the larger of dropping one item from either side.
- The grid takes O(mn) time and space.
- Walking back from the corner rebuilds one longest common subsequence.

**You now know how to compare two sequences with a grid.** Next, lesson 21.2 uses a similar grid to
work out what a customer meant to type.
