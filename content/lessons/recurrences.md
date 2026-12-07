---
slug: recurrences
title: "Recurrences"
topic: sorting
kind: concept
summary: "A recurrence like T(n) = 2T(n/2) + n describes a recursive algorithm's time. A recursion tree solves it, and the master theorem covers the common shapes."
goal: "Write the recurrence for a recursive algorithm, solve it with a recursion tree, and use the master theorem's three cases, knowing when it doesn't apply."
requires: [merge-sort, growth-rates]
aliases: [divide-and-conquer-recurrence, master-theorem-for-divide-and-conquer]
tags: [analysis, recurrences, master-theorem, divide-and-conquer]
related: [merge-sort, quicksort, binary-search]
---
## Why you need it

> **Key idea:** a recursive algorithm's running time is defined **in terms of itself**.

Lesson 9.3 found merge sort's O(n log n) from a picture. Every divide-and-conquer algorithm in the
rest of the course needs the same kind of reasoning: quicksort, quickselect, binary search, tree
operations. This lesson gives you a way to write the cost down and a shortcut that solves the
common cases in one step.

## Writing a recurrence

> **Key idea:** a **recurrence** gives the time for size n using the times for smaller sizes.

Write T(n) for the time on an input of size n. Then read it off the code: one term for each
recursive call, plus the work done outside the calls.

| Algorithm | What the code does | Recurrence |
|---|---|---|
| merge sort (9.3) | two calls on halves, then a merge of n items | T(n) = 2T(n/2) + n |
| binary search (8.1) | one call on a half, plus a comparison | T(n) = T(n/2) + 1 |
| `add_up()` (7.2) | one call on n − 1 items, plus a slice that copies them | T(n) = T(n − 1) + n |

Each also has a base case, such as T(1) = 1, but it rarely changes the Big-O answer. The last row
holds a surprise: `add_up()` looks like O(n), but `orders[1:]` copies the list on every call, so it
is O(n²).

## The recursion tree

> **Key idea:** draw the calls as a tree, add up each **level**, then add up the levels.

For merge sort, the top call does n work and makes two calls of size n/2. Each does n/2 work and
makes two calls of size n/4, and so on:

![A recursion tree. The top call costs n and makes two calls of size n/2, which make four of size n/4, then eight of size n/8. Each level adds up to n, and there are about log2 n levels, so the total is n log n.](images/recursion-tree-nlogn.svg)

Level k has 2ᵏ calls of size n/2ᵏ, so every level adds up to n. The sizes reach 1 after log₂ n
halvings, so there are about log₂ n levels, and the total is n log₂ n. You can check it by
computing the recurrence directly:

```python
# recurrence.py
import math


def t(n: int) -> int:
    """Merge sort's work: T(n) = 2T(n/2) + n, with T(1) = 0."""
    if n == 1:
        return 0
    return 2 * t(n // 2) + n


for n in [8, 1024, 1_048_576]:
    print(f"n = {n:>9,}   T(n) = {t(n):>10,}   n log2 n = {n * math.log2(n):>10,.0f}")
```

`python recurrence.py` prints:

```text
n =         8   T(n) =         24   n log2 n =         24
n =     1,024   T(n) =     10,240   n log2 n =     10,240
n = 1,048,576   T(n) = 20,971,520   n log2 n = 20,971,520
```

The same method on binary search gives one call per level, each costing 1, over log₂ n levels:
O(log n).

## The master theorem

> **Key idea:** the **master theorem** compares the work at the **top** of the tree with the work at the **bottom**.

Many divide-and-conquer recurrences have the shape T(n) = a·T(n/b) + f(n): a calls, each on an input
b times smaller, plus f(n) work outside the calls. Their recursion trees all look alike. The top call
does f(n) work. At the bottom there are n^(log_b a) tiny calls, written "n to the power log base b
of a". Which one dominates decides the answer:

| Case | In plain words | Answer | Example |
|---|---|---|---|
| leaves win | f(n) grows clearly slower than n^(log_b a) | O(n^(log_b a)) | T(n) = 4T(n/2) + n is O(n²) |
| levels tie | f(n) grows like n^(log_b a) | O(n^(log_b a) × log n) | merge sort: O(n log n) |
| root wins | f(n) grows clearly faster than n^(log_b a) | O(f(n)) | T(n) = 2T(n/2) + n² is O(n²) |

For merge sort, a = 2 and b = 2, so n^(log₂ 2) = n, the same as f(n) = n: a tie, and the answer is
n × log n. For binary search, a = 1 and b = 2, so n^(log₂ 1) = n⁰ = 1, the same as f(n) = 1: a tie
again, giving O(log n).

A real "leaves win" case is inside Python. Multiplying two huge integers digit by digit is O(n²).
CPython uses Karatsuba's method for big enough numbers, which needs three half-size products
instead of four: T(n) = 3T(n/2) + n. Then n^(log₂ 3) is about n^1.58, which beats n².

> **You might think:** every recurrence fits the master theorem.
>
> **Actually:** it only covers T(n) = a·T(n/b) + f(n) with clear winners. Other shapes need the
> recursion tree.

## When it doesn't apply

> **Key idea:** if the size shrinks by **subtraction**, or the split is uneven, draw the tree instead.

- **Size goes down by one.** T(n) = T(n − 1) + n has no n/b. Its tree is a single path with costs
  n, n − 1, n − 2, …, 1, which add up to about n²/2: O(n²). Quicksort's worst case (lesson 10.2)
  has exactly this shape.
- **Uneven splits.** T(n) = T(n/3) + T(2n/3) + n has two different sizes. Its tree still costs at
  most n per level, with about log n levels: O(n log n).
- **f(n) between two cases.** T(n) = 2T(n/2) + n log n grows only a little faster than n, not
  clearly faster. The basic theorem can't decide; the tree gives O(n log² n).

## Common mistakes

- **Forgetting the work outside the calls.** A hidden slice or copy adds to f(n), as in `add_up()`.
- **Counting calls instead of work.** Two calls on halves is 2T(n/2), not T(n).
- **Forcing the master theorem on T(n − 1).** It needs sizes divided by b; use the tree.
- **Mixing up a and b.** a is the number of calls; b is how many times smaller each one is.

## Recap

- A recurrence writes T(n) using smaller sizes, read straight off the recursive code.
- A recursion tree solves it: add each level, then add the levels.
- Merge sort: n per level times log₂ n levels is O(n log n).
- The master theorem for T(n) = a·T(n/b) + f(n): leaves win, levels tie, or root wins.
- Subtracting sizes, uneven splits and in-between f(n) need the recursion tree.

**You now know how to analyse recursive algorithms, and chapter 9 is done.** Next, lesson 10.1
sorts with a different split: quicksort.
