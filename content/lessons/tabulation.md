---
slug: tabulation
title: "Tabulation"
topic: dp-basics
kind: task
summary: "Fill a table of answers from the smallest amount upwards, with no recursion. Then walk back through the table to list the tokens themselves."
goal: "Solve fewest tokens bottom-up with a table, rebuild the actual tokens from it, and choose between memoization and tabulation."
requires: [dynamic-programming]
aliases: [tabulation-bottom-up-dp, coin-change-fewest-coins, reconstructing-dp-solutions]
tags: [dynamic-programming, tabulation, change-making]
related: [dynamic-programming, knapsack]
---
## Why you need it

> **Key idea:** **tabulation** fills the answers **smallest first** in a loop, so nothing is recursive.

Memoization (lesson 20.1) fixed the speed, but 10,000 points still hit the recursion limit. And the
till doesn't only need to know **how many** tokens to pay; it needs to know **which** ones. Filling
a table from the bottom up solves both.

## Filling the table

> **Key idea:** when you reach amount a, **every smaller amount is already solved**.

Make a list `best` with one slot for each amount from 0 up to the target. `best[0]` is 0. Then go
upwards: for amount `a`, try each token as the last one paid, and look up `best[a - token]`, which
is already filled in because it's smaller. A second list, `last`, records which token gave the best
answer, so the tokens can be listed later:

```python
# table_coins.py
import math


def fewest_table(amount: int, tokens: list[int]) -> tuple[list[float], list[int]]:
    """best[a]: fewest tokens for a; last[a]: the token used last to get there."""
    best: list[float] = [0] + [math.inf] * amount
    last = [0] * (amount + 1)
    for a in range(1, amount + 1):
        for token in tokens:
            if token <= a and best[a - token] + 1 < best[a]:
                best[a] = best[a - token] + 1
                last[a] = token
    return best, last
```

```python
>>> from table_coins import fewest_table
>>> best, last = fewest_table(12, [1, 3, 4])
>>> best
[0, 1, 2, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3]
>>> best_big, _ = fewest_table(10_000, [1, 3, 4])
>>> best_big[10_000]
2500
```

10,000 points is no problem now: two plain loops, n × k steps, and no call stack. The table is
the same set of answers the memo held; only the order of filling it changed.

## Which tokens?

> **Key idea:** **walk back** from the target: the last token used, then the last token for what's left.

`last[a]` is the token paid last for amount `a`. Pay it, step back to `a - last[a]`, and repeat until
you reach 0:

![The fewest-tokens table and the walk back from 6](images/fewest-table.svg)

```python
# table_coins.py (continued)


def tokens_for(amount: int, tokens: list[int]) -> list[int] | None:
    """Walk back through last[] to list the tokens themselves."""
    best, last = fewest_table(amount, tokens)
    if best[amount] == math.inf:
        return None
    paid = []
    while amount > 0:
        paid.append(last[amount])
        amount -= last[amount]
    return paid
```

```python
>>> from table_coins import tokens_for
>>> tokens_for(6, [1, 3, 4])
[3, 3]
>>> tokens_for(30, [1, 3, 4])
[3, 3, 4, 4, 4, 4, 4, 4]
>>> tokens_for(3, [2]) is None
True
```

Rebuilding an answer this way works for almost every DP problem: store how each cell got its best
value, then follow those choices back from the final cell.

## Memoization or tabulation?

> **Key idea:** same answers, same speed class; pick by **which subproblems you need** and **how deep** it goes.

| | Memoization (top-down) | Tabulation (bottom-up) |
|---|---|---|
| Order | recursion decides | you choose: smallest first |
| Solves | only the subproblems it reaches | every subproblem up to the target |
| Depth | recursion; can hit the limit | loops; no limit |
| Easiest when | the recursion is natural to write | the order of subproblems is clear |

Start with whichever is easier to get right. Many people write the recursion first, check it on
small inputs, and then turn it into a table.

## Try it

The till also wants to know how many different ways there are to pay an amount, if the order of
tokens doesn't matter. Write `ways(amount, tokens)` with a table `w`, where `w[0] = 1`. Loop over
the tokens on the outside and the amounts on the inside, adding `w[a - token]` to `w[a]`. Looping
tokens on the outside counts each mix of tokens once, not once per order.

Check your work: `ways(6, [1, 3, 4])` is 4, and `ways(10, [1, 3, 4])` is 8.

## Common mistakes

- **Filling the table in the wrong order.** Every cell must only read cells that are already filled.
- **Forgetting the base case.** Without `best[0] = 0`, nothing else can ever be filled in.
- **Throwing away how each cell was filled.** Without `last`, you know the count but not the tokens.
- **Making the table too small.** It needs `amount + 1` slots, for 0 through `amount`.

## Recap

- Tabulation fills subproblem answers smallest first, in loops.
- It needs no recursion, so large inputs don't hit the recursion limit.
- Fewest tokens bottom-up is O(n × k) for amount n and k tokens.
- Storing the choice behind each cell lets you walk back to rebuild the answer.
- Memoization and tabulation give the same answers; choose by depth and convenience.

**You now know how to build a DP table and read an answer back out of it.** Next, lesson 20.3 uses a
two-dimensional table to plan catering on a budget.
