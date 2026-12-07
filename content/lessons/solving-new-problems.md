---
slug: solving-new-problems
title: "Solving a new problem"
topic: hard-problems-and-practice
kind: concept
summary: "A method for problems you've never seen: restate, try small examples, write the brute force, find the slow part, pick a tool. Plus a clue-to-technique table."
goal: "Apply a step-by-step method to an unfamiliar problem, map clues in a problem to the techniques of this course, and test a fast solution against brute force."
requires: [hard-problems, hash-tables, correctness]
aliases: []
tags: [problem-solving, practice, method]
related: [hard-problems, correctness, project-delivery-planner]
---
## Why you need it

> **Key idea:** new problems are rarely new **inside**: most are a known technique in a new costume.

You've met over twenty techniques in this course, each with a café example to go with it. The hard
part of a new problem is noticing **which** technique it needs. This lesson gives you a method to
follow when you're stuck, works one example through it, and ends with a table of clues that point
to each technique.

## The method

> **Key idea:** **brute force first**, then find the slow part, then make only that part faster.

![Six steps for solving a new problem](images/problem-solving-loop.svg)

1. **Restate it.** In your own words: what goes in, what comes out, what counts as correct?
2. **Try small examples by hand**, including awkward ones: empty input, one item, ties, no answer.
3. **Write the brute force.** The slow, obvious version that tries everything. It's usually short,
   and it's almost always right.
4. **Find the slow part.** Which loop repeats work? What question is it asking over and over?
5. **Pick a tool** that answers that question faster: a dict, a heap, sorting, a table.
6. **Test the fast version against the brute force** on many random small inputs (lesson 1.2).

## A worked example

> **Key idea:** "look for a partner" inside a loop is a **lookup**, and lookups are what dicts are for.

The café's voucher is worth exactly 7.30 euros, and it only works on two orders whose totals add up
to exactly that. Given today's order totals, find two different orders that use it up.

**Restate:** input, a list of totals in cents and the voucher amount; output, the indexes of two
different orders whose totals add up to the voucher, or `None`.

**Small examples:** `[450, 320, 280, 610]` with 730 gives orders 0 and 2. `[365, 200]` with 730
gives `None`: order 0 can't be used twice. `[365, 200, 365]` gives orders 0 and 2.

**Brute force**, then the faster version:

```python
# pairs.py
def pair_slow(totals: list[int], voucher: int) -> tuple[int, int] | None:
    """Brute force: try every pair of different orders. O(n²)."""
    for i in range(len(totals)):
        for j in range(i + 1, len(totals)):
            if totals[i] + totals[j] == voucher:
                return i, j
    return None


def pair_fast(totals: list[int], voucher: int) -> tuple[int, int] | None:
    """Remember each total seen so far; look up the partner in O(1). O(n)."""
    seen: dict[int, int] = {}  # total -> index of an order with that total
    for j, total in enumerate(totals):
        i = seen.get(voucher - total)
        if i is not None:
            return i, j
        seen.setdefault(total, j)
    return None
```

**The slow part** is the inner loop: for each order, it searches every later order for the one
partner total, `voucher - totals[i]`. That's a lookup, so a dict (lesson 6.1) answers it in O(1).
The fast version walks once, asking "have I already seen my partner?" before remembering itself.

**Test against the brute force**, then measure:

```python
# check_pairs.py
import random
import time

from pairs import pair_fast, pair_slow

rng = random.Random(24)
for _ in range(1_000):
    totals = [rng.randint(1, 20) for _ in range(rng.randint(0, 8))]
    voucher = rng.randint(1, 40)
    slow, fast = pair_slow(totals, voucher), pair_fast(totals, voucher)
    assert (slow is None) == (fast is None)
    if fast is not None:
        i, j = fast
        assert i < j and totals[i] + totals[j] == voucher
print("pair_fast agrees with pair_slow on 1,000 random days")

totals = [rng.randrange(100, 2_000) * 2 for _ in range(5_000)]  # all even, so an odd voucher never fits
for find in (pair_slow, pair_fast):
    start = time.perf_counter()
    find(totals, 1_001)
    print(f"{find.__name__}: {time.perf_counter() - start:.4f} s")
```

`python check_pairs.py` prints:

```text
pair_fast agrees with pair_slow on 1,000 random days
pair_slow: 0.2532 s
pair_fast: 0.0004 s
```

The two versions may pick different pairs when several work, so the test checks that both find one
or neither does, and that the fast pair is valid. With 5,000 orders and no possible pair, the dict
version is over 600 times faster.

## Clues and techniques

> **Key idea:** certain **words in a problem** are clues to the technique it needs.

| If the problem says… | Try | Lessons |
|---|---|---|
| "have I seen this?", "how many of each?" | a dict, set or `Counter` | 6.1 |
| sorted input, "find the boundary", "smallest value that works" | binary search | 8.1–8.4 |
| pairs in sorted data, "a window of k items" | two pointers, sliding window | 3.3 |
| "next greater", matching brackets, undo | a stack, a monotonic stack | 5.1, 5.3 |
| "the k largest", "always the most urgent next" | a heap | 12.1–12.3 |
| "in order", "within a range", keys that change | a balanced search tree, or a sorted list with bisect | 13–14, 8.3 |
| places and links, routes, "fewest steps" | a graph with BFS or DFS | 16 |
| "must happen before" | topological sort | 16.4 |
| "fastest" or "cheapest" route | Dijkstra, or Bellman–Ford with negatives | 17 |
| "groups that merge", "connect everything cheaply" | union-find, a minimum spanning tree | 18 |
| "best step now, never undone", with a proof | greedy | 19 |
| "the best total", choices that repeat smaller choices | dynamic programming | 20–21 |
| "list every", "all arrangements" | backtracking | 22 |
| find text, prefixes, autocomplete | string matching, a trie | 23 |
| every order of n things, and n is large | probably NP-hard: heuristics, small exact search | 24.1 |

The clues are hints, not rules. When nothing fits, the brute force still gives you a correct answer
to test your ideas against.

## Practice

> **Key idea:** the method sticks only with **practice** on problems you haven't seen.

The [Coding Problems](https://learn-with-will.github.io/coding-problems/) course on this site works
through classic interview problems one at a time, with tested solutions and plain explanations. Before reading each solution, try the method above: restate, small examples,
brute force, slow part, tool, test.

## Common mistakes

- **Starting with the clever solution.** Without a brute force, you have nothing to test it against.
- **Skipping the awkward examples.** Empty input, ties and "no answer" are where bugs hide.
- **Optimising the wrong loop.** Find what repeats before choosing a tool.
- **Matching a clue too literally.** "Shortest" with no weights is BFS, not Dijkstra.

## Recap

- Restate, try small examples, write the brute force, find the slow part, pick a tool, test.
- The brute force is short, almost always right, and the test oracle for faster versions.
- "Look for a partner" inside a loop is a lookup: a dict makes it O(1).
- Words in a problem often point to the technique it needs.
- The Coding Problems course is the place to practise the method.

**You now have a method for problems you've never seen.** Next, lesson 24.3 is the final project: a
delivery planner that combines four techniques from Track 3.
