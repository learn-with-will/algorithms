---
slug: dynamic-programming
title: "Dynamic programming"
topic: dp-basics
kind: concept
summary: "Plain recursion for the fewest tokens asks the same small questions millions of times. Remember each answer once, and it takes a fraction of a millisecond."
goal: "Spot overlapping subproblems and optimal substructure, and speed up a recursive solution with memoization, using a dict and functools.cache."
requires: [greedy-change-fails, recursion, call-stack, hash-tables]
aliases: [overlapping-subproblems, optimal-substructure-explained, memoization-top-down-dp]
tags: [dynamic-programming, memoization, recursion]
related: [tabulation, knapsack, greedy-change-fails]
---
## Why you need it

> **Key idea:** **dynamic programming** solves each small question **once** and reuses the answer.

Lesson 19.4 left the loyalty till with a problem: greedy pays too many tokens for some amounts. The
correct answer is easy to describe: try every token as the first one, and keep the best. Written as
plain recursion, though, it becomes hopelessly slow, and the reason is a pattern you'll see
again and again. Fixing it is called **dynamic programming** (DP), and it's one of the most useful
techniques in this course.

## Trying every first token

> **Key idea:** the fewest tokens for an amount is **1 + the fewest for what's left**, for the best first token.

To pay `amount`, the first token is a 1, a 3 or a 4. Whichever it is, the rest must be paid as
cheaply as possible. So the answer is 1 plus the smallest of `fewest(amount - 1)`, `fewest(amount -
3)` and `fewest(amount - 4)`. Paying 0 takes no tokens. The code counts its own calls:

```python
# slow_coins.py
import math

TOKENS = [1, 3, 4]
calls = 0


def fewest(amount: int, tokens: list[int]) -> float:
    """Fewest tokens that add up to amount; math.inf if it can't be done."""
    global calls
    calls += 1
    if amount == 0:
        return 0
    best = math.inf
    for token in tokens:
        if token <= amount:
            best = min(best, 1 + fewest(amount - token, tokens))
    return best
```

```python
>>> from slow_coins import fewest, TOKENS
>>> fewest(6, TOKENS)
2
>>> fewest(30, TOKENS)
8
```

It's correct, unlike greedy: two tokens for 6. `math.inf` stands for "can't be paid", and adding 1
to it is still infinity, so impossible amounts never win the `min`.

## Overlapping subproblems

> **Key idea:** the recursion **asks the same question** many times, so the work explodes.

Count the calls:

```python
# count_calls.py
import slow_coins

for amount in (10, 20, 30):
    slow_coins.calls = 0
    slow_coins.fewest(amount, slow_coins.TOKENS)
    print(f"{amount}: {slow_coins.calls:,} calls")
```

`python count_calls.py` prints:

```text
10: 168 calls
20: 20,736 calls
30: 2,550,408 calls
```

Each 10 more points multiplies the work by over a hundred. But there are only 31 different amounts
from 0 to 30. The recursion keeps asking the same small questions:

![The calls made by fewest(6)](images/fewest-call-tree.svg)

When a problem breaks into smaller problems that **repeat**, it has **overlapping subproblems**. Merge
sort's halves never repeat, so remembering answers wouldn't help there. Here they repeat constantly.

The second ingredient is **optimal substructure**, from lesson 19.1: the best answer is built from
best answers to smaller problems. The best way to pay 30 is one token plus the best way to pay the
rest. Problems with both ingredients are made for dynamic programming.

## Memoization

> **Key idea:** **memoization** stores each answer in a dict the first time and looks it up after that.

Keep a dict from amount to answer. Before working an amount out, look it up; after working it out,
store it. Each amount is now computed once:

```python
# memo_coins.py
import math
from functools import cache


def fewest_memo(amount: int, tokens: list[int]) -> float:
    """The same recursion, but each amount is worked out only once."""
    memo: dict[int, float] = {0: 0}

    def solve(left: int) -> float:
        if left not in memo:
            memo[left] = min((1 + solve(left - t) for t in tokens if t <= left), default=math.inf)
        return memo[left]

    return solve(amount)
```

The `default=math.inf` covers an amount where no token fits. For 30 points, `solve` runs a few times
per amount, about 90 calls instead of 2.5 million, and finishes in well under a millisecond.

Python can keep the memo for you. `functools.cache` wraps a function and remembers its result for
every argument it has seen. The arguments become dict keys, so they must be hashable: the tokens
are passed as a tuple, not a list:

```python
# memo_coins.py (continued)


@cache
def fewest_cached(amount: int, tokens: tuple[int, ...]) -> float:
    """functools.cache keeps the memo for you; arguments must be hashable."""
    if amount == 0:
        return 0
    return min((1 + fewest_cached(amount - t, tokens) for t in tokens if t <= amount), default=math.inf)
```

```python
>>> from memo_coins import fewest_memo, fewest_cached
>>> fewest_memo(30, [1, 3, 4]), fewest_cached(30, (1, 3, 4))
(8, 8)
>>> fewest_memo(7, [5, 2]), fewest_memo(3, [2])
(2, inf)
```

With n different amounts and k tokens, memoization does **O(n × k)** work, down from exponential.

## Still recursion

> **Key idea:** memoization keeps the **recursion depth**, so very large inputs still hit Python's limit.

Ask for 10,000 points and both versions fail with `RecursionError`: the first call reaches 0 by
taking a 1-point token at a time, 10,000 calls deep, far past Python's limit of 1,000 (lesson 7.2).
Lesson 20.2 fills the same answers in a loop instead, with no recursion at all.

## Common mistakes

- **Memoizing a function with no repeats.** If subproblems never repeat, the memo is pure overhead.
- **Passing a list to a `@cache` function.** Lists aren't hashable, so the call raises `TypeError`.
- **A shared memo that outlives its inputs.** A memo keyed only by amount is wrong for a different
  set of tokens. Keep it inside the call, or put the tokens in the key.
- **Raising the recursion limit to go deeper.** Tabulation (lesson 20.2) removes the recursion instead.

## Recap

- Dynamic programming solves each subproblem once and reuses the answer.
- It needs overlapping subproblems and optimal substructure.
- Plain recursion for 30 points makes 2,550,408 calls; with memoization, about 90.
- Memoize with a dict, or with `functools.cache` and hashable arguments.
- Memoization is still recursive, so deep inputs hit the recursion limit.

**You now know what dynamic programming is and how memoization makes it fast.** Next, lesson 20.2
fills the answers bottom-up in a table, with no recursion at all.
