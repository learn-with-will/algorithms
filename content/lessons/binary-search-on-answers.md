---
slug: binary-search-on-answers
title: "Binary search on answers"
topic: searching
kind: task
summary: "When you can test 'is this answer good enough?' and the yes/no flips only once, binary search finds the best answer in a few tests instead of trying every one."
goal: "Find the best answer to an optimization problem by binary searching over possible answers with a yes/no check, and recognise when that works."
requires: [binary-search, bisect-module]
aliases: [binary-search-on-answer-spaces]
tags: [searching, binary-search, optimization, technique]
related: [binary-search, greedy-algorithms, bisect-module]
---
## Why you need it

> **Key idea:** sometimes the thing you search for isn't in a list: it's the **answer** itself.

At the morning rush, twelve tickets hang on the rail, each needing a few minutes of work. Three
baristas share them. To keep customers served in the order they paid, each barista takes a run of
**consecutive** tickets from the rail. How should the tickets be split so the rush is over as soon
as possible, and how soon is that?

Trying every way to split twelve tickets into three runs is slow, and it gets much worse with more
tickets. But a different question is easy: "**can** three baristas finish within 18 minutes?" This
lesson turns the easy yes/no question into the best answer with binary search.

## A yes/no check

> **Key idea:** for a given time limit, **one pass** along the rail says how many baristas are needed.

Walk along the rail, giving tickets to the current barista until the next one would take them past
the limit. Then start the next barista:

```python
# rush.py
def baristas_needed(minutes: list[int], limit: int) -> int:
    """How many baristas finish these tickets, in order, within limit minutes each."""
    needed, load = 1, 0
    for m in minutes:
        if load + m > limit:
            needed += 1  # this ticket starts the next barista's run
            load = 0
        load += m
    return needed
```

Packing each run as full as it can go never needs more baristas than any other split, so this
single O(n) pass is the exact answer for that limit. (It assumes the limit is at least the longest
ticket.)

```python
>>> from rush import baristas_needed
>>> minutes = [4, 2, 6, 3, 5, 2, 7, 4, 3, 6, 2, 5]
>>> [baristas_needed(minutes, limit) for limit in [16, 17, 18, 19]]
[4, 4, 3, 3]
```

So 18 minutes is enough for three baristas and 17 isn't.

## Searching the answers

> **Key idea:** the answer lies between two **bounds**; binary search between them using the check.

The finishing time can't be less than the longest ticket (7 minutes), and it's never more than all
the tickets together (49 minutes, one barista doing everything). Somewhere in 7 to 49 is the
smallest limit that three baristas can meet. Search that range, asking the check at each `mid`:

```python
# rush.py (continued)
def earliest_finish(minutes: list[int], baristas: int) -> int:
    low, high = max(minutes), sum(minutes)
    while low < high:
        mid = (low + high) // 2
        if baristas_needed(minutes, mid) <= baristas:
            high = mid  # mid is enough: the answer is mid or less
        else:
            low = mid + 1  # mid is too tight: the answer is more
    return low
```

```python
>>> from rush import earliest_finish
>>> earliest_finish([4, 2, 6, 3, 5, 2, 7, 4, 3, 6, 2, 5], 3)
18
```

This is the half-open style from lesson 8.2, searching for the first limit that says yes. It asks
the check only 6 times (28, 17, 23, 20, 19 and 18 minutes) instead of trying up to 43 limits one by
one. With t total minutes and n tickets, it costs O(n log t).

## When it works

> **Key idea:** the yes/no answer must flip only **once** as the candidate grows.

Binary search on answers needs one property: if a limit is enough, every bigger limit is enough
too. A barista who can finish in 18 minutes can certainly finish in 19. So, lined up by limit, the
answers are a run of "no" followed by a run of "yes", and binary search finds the boundary:

![Limits from 14 to 25 minutes. For 14 to 17 the check says no, four baristas are needed. From 18 upwards it says yes, three are enough. The first yes, 18, is the answer.](images/answer-search-flip.svg)

Problems with this shape show up often. Look for "the smallest X such that ..." or "the largest X
such that ...", where making X bigger (or smaller) only ever makes the condition easier to meet:
the smallest delivery van that carries every order, or the latest time to start baking and still
open on time. If the yes/no answers could flip back and forth, binary search would skip right over
the best answer.

## Try it

The new espresso machine has a speed setting: at speed `s` it pulls `s` shots a minute, so a ticket
of `x` shots takes `math.ceil(x / s)` minutes. Slower is quieter. The morning's tickets need
`[6, 3, 8, 5, 4, 7, 2, 9]` shots.

1. Write `minutes_at(shots, speed)`, the total minutes at one speed.
2. Write `slowest_speed(shots, limit)`, which binary searches the speeds from 1 to `max(shots)` for
   the slowest one whose total is within `limit` minutes.

Check your work: `minutes_at(shots, 3)` is 17 and `minutes_at(shots, 4)` is 14, so
`slowest_speed(shots, 15)` returns 4. `slowest_speed(shots, 30)` returns 2.

## Common mistakes

- **A check whose answers flip more than once.** Binary search then misses the best answer.
- **Bounds that leave out the answer.** Start with a `low` that is surely too small or just enough,
  and a `high` that is surely enough.
- **Mixing up the moves.** If `mid` is enough, keep it: `high = mid`. If not, `low = mid + 1`.
- **A check that isn't exact.** The search is only as right as the yes/no question it asks.

## Recap

- Some problems are easier to check than to solve: "is X enough?" instead of "what is the best X?".
- If the yes/no answer flips only once as X grows, binary search over X finds the best X.
- Bound the answer, then search with the half-open style for the first "yes".
- The cost is the cost of one check times log of the range: here O(n log t).

**You now know how to binary search for an answer, and chapter 8 is done.** Next, lesson 9.1 starts
chapter 9 with sorting in Python.
