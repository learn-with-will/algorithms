---
slug: greedy-change-fails
title: "Change that isn't the fewest coins"
topic: greedy
kind: troubleshoot
summary: "With tokens worth 1, 3 and 4, the greedy till pays 6 as 4 + 1 + 1 instead of 3 + 3. Find out why the greedy choice breaks and how to check a coin set."
goal: "Recognise when greedy change gives too many coins, explain which property fails, and test a coin set against a correct fewest-coins search."
requires: [greedy-algorithms, breadth-first-search]
aliases: [when-greedy-fails-vs-dp]
tags: [greedy, change-making, debugging, breadth-first-search]
related: [greedy-algorithms, dynamic-programming, breadth-first-search]
---
## What you see

> **Key idea:** the **same** greedy code that's perfect for euros pays **too many** tokens with another set.

The café starts a loyalty scheme. Regulars collect tokens worth 1, 3 and 4 points, and the till pays
out rewards with `make_change` from lesson 19.1. A customer due 6 points gets three tokens:

```python
>>> from change import make_change
>>> make_change(6, [1, 3, 4])
[4, 1, 1]
>>> make_change(6, [5, 2])
[5]
```

![Paying 6 with tokens 1, 3 and 4](images/coins-1-3-4.svg)

Two 3-point tokens would do. The second call is worse: with tokens of 5 and 2 points, greedy takes
the 5, can't pay the last point, and quietly returns tokens worth 5 instead of 6, though 2 + 2 + 2
works.

## Why it happens

> **Key idea:** the **greedy-choice property** fails: **no** best way to pay 6 starts with a 4.

Greedy is correct only when some best answer starts with the greedy choice (lesson 19.1). For 6
points the best answer is 3 + 3, and no two-token answer includes a 4, because 6 − 4 = 2 can't be
paid with one token. Once greedy commits to the 4, it never reconsiders, so it's stuck with 1 + 1.

Euro coins were chosen so that the largest coin is always safe; coin sets like that are called
**canonical**. Many sets aren't. Add a 20-cent coin to a set of 1, 5, 10 and 25, and 40 cents comes
out as 25 + 10 + 5 instead of 20 + 20. The code is fine. Using it on these tokens assumes a property
they don't have.

## How to fix it

> **Key idea:** **test** the coin set against a method that's always right, or **use that method** instead.

First, make the bug loud. Greedy should never return change that adds up to the wrong amount. If
anything is left when the loop ends, raise an error instead of returning.

Then find out whether greedy is safe for your tokens. A correct fewest-coins answer comes from
breadth-first search (lesson 16.2): the amounts are the vertices, and paying one token is an edge to
a smaller amount. BFS reaches 0 in the fewest edges, which means the fewest tokens:

```python
# fewest.py
from collections import deque

from change import make_change


def fewest_coins(amount: int, coins: list[int]) -> int | None:
    """Breadth-first search over amounts: each coin is one step down."""
    steps = {amount: 0}
    queue = deque([amount])
    while queue:
        left = queue.popleft()
        if left == 0:
            return steps[0]
        for coin in coins:
            if coin <= left and left - coin not in steps:
                steps[left - coin] = steps[left] + 1
                queue.append(left - coin)
    return None  # these coins can't pay this amount
```

Compare the two for every amount up to a limit, and report the first one where greedy loses:

```python
# fewest.py (continued)


def first_failure(coins: list[int], up_to: int) -> int | None:
    """The smallest amount where greedy uses more coins than it needs."""
    for amount in range(1, up_to + 1):
        if len(make_change(amount, coins)) != fewest_coins(amount, coins):
            return amount
    return None
```

```python
>>> from fewest import first_failure, fewest_coins
>>> first_failure([1, 3, 4], 100)
6
>>> first_failure([1, 5, 10, 20, 25], 100)
40
>>> fewest_coins(6, [1, 3, 4])
2
>>> from change import EURO_COINS
>>> first_failure(EURO_COINS, 1000) is None
True
```

For euro coins it finds no failure up to 10 euros. For the loyalty tokens it finds 6 straight away,
so the till shouldn't use greedy for them. You have two options:

- **Change the token values** to a canonical set, such as 1, 2 and 5, and check it the same way.
- **Use an exact method.** `fewest_coins` works, but it does a whole search for each amount.
  Chapter 20 builds a table that answers every amount at once, with dynamic programming.

## Recap

- Greedy change gives the fewest coins only for canonical coin sets, like the euro.
- With tokens 1, 3 and 4, greedy pays 6 as 4 + 1 + 1; the best is 3 + 3.
- The greedy-choice property fails: no best answer starts with the 4.
- Without a 1, greedy can get stuck and return the wrong total; raise an error instead.
- Test a coin set against an exact method, such as BFS over amounts, before trusting greedy.

**You now know how to catch a greedy algorithm that's quietly wrong.** Next, chapter 20 solves fewest
coins for any token set with dynamic programming.
