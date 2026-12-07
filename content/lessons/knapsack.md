---
slug: knapsack
title: "The 0/1 knapsack"
topic: dp-basics
kind: task
summary: "Pick catering dishes for the most value within a budget, each dish at most once. Solve it with a 2-D table, then a single row, and see why greedy fails."
goal: "Solve the 0/1 knapsack with a 2-D DP table and then a single row, explain why greedy by value per euro fails here, and rebuild the chosen items."
requires: [tabulation, greedy-algorithms]
aliases: [knapsack-0-1-state-and-space-optimization]
tags: [dynamic-programming, knapsack, tabulation]
related: [tabulation, greedy-algorithms, hard-problems]
---
## Why you need it

> **Key idea:** when each item is **all or nothing**, greedy can't be trusted, but a DP table can.

An office books the café for a lunch meeting with a budget of 100 euros. Each dish on the catering
menu has a price and a score: how many guests it pleases. Each dish can be ordered once, or not at
all. Which dishes please the most guests within the budget? This is the **0/1 knapsack** problem:
0/1 because each item is either left out or taken whole, unlike the bean bag in lesson 19.1.

## Greedy falls short

> **Key idea:** best value per euro first gives **110**; the best menu gives **120**.

```python
# knapsack.py
type Dish = tuple[str, int, int]  # (dish, cost in euros, guests it pleases)

MENU: list[Dish] = [
    ("sandwich tray", 50, 60), ("fruit platter", 30, 35), ("cake", 40, 50),
    ("scones", 20, 22), ("cheese board", 60, 70),
]
```

Sorted by guests per euro, cake (1.25) comes first, then the sandwich tray (1.2). Together they cost
90 euros and please 110 guests, and nothing else fits in the last 10 euros. But cake and the cheese
board cost exactly 100 and please 120. Greedy wasted 10 euros of budget it couldn't fill; with
fractions allowed, it could have filled them with part of a dish. Without fractions, the
greedy-choice property fails.

## The table

> **Key idea:** `table[i][b]` is the best score using **the first i dishes** within **budget b**.

Two numbers describe a subproblem here: how many dishes you've considered, and how much budget you
have. For dish i and budget b there are two choices:

- **Skip dish i.** The best is `table[i - 1][b]`: the first i − 1 dishes, same budget.
- **Take dish i**, if it fits. Its score plus `table[i - 1][b - cost]`: the best from the other
  dishes with what's left.

Take the larger. Row 0, with no dishes, is all zeros:

```python
# knapsack.py (continued)


def best_menu(menu: list[Dish], budget: int) -> int:
    """0/1 knapsack: table[i][b] is the best score from the first i dishes within budget b."""
    table = [[0] * (budget + 1) for _ in range(len(menu) + 1)]
    for i, (_, cost, score) in enumerate(menu, start=1):
        for b in range(budget + 1):
            table[i][b] = table[i - 1][b]  # skip dish i
            if cost <= b:
                table[i][b] = max(table[i][b], table[i - 1][b - cost] + score)  # take it
    return table[len(menu)][budget]
```

```python
>>> from knapsack import MENU, best_menu
>>> best_menu(MENU, 100)
120
>>> best_menu(MENU, 70)
85
```

![The knapsack table for the catering menu](images/knapsack-table.svg)

The picture shows only the budgets that are multiples of 10, since every price is; the code fills
every euro. With n dishes and budget B, the table has (n + 1) × (B + 1) cells, each filled in O(1),
so the algorithm is **O(n × B)** in time and space.

That looks polynomial, but B is a **number in the input**, not a count of items. Add one digit to
the budget and the table gets ten times wider. An algorithm like this, polynomial in a number's
**value** but not in its length, is called **pseudo-polynomial**. No known algorithm solves the 0/1 knapsack in time
polynomial in the input's size; chapter 24 explains what that means.

## A single row

> **Key idea:** each row reads only the row above, so one row, filled **right to left**, is enough.

Row i only reads row i − 1. Keep one row and update it in place, going from the **largest** budget
down. Then `row[b - cost]` still holds the old value, from before this dish was considered:

```python
# knapsack.py (continued)


def best_menu_row(menu: list[Dish], budget: int) -> int:
    """The same answer with one row: O(B) space instead of O(n × B)."""
    row = [0] * (budget + 1)
    for _, cost, score in menu:
        for b in range(budget, cost - 1, -1):  # downwards, so each dish is used at most once
            row[b] = max(row[b], row[b - cost] + score)
    return row[budget]
```

```python
>>> from knapsack import MENU, best_menu_row
>>> best_menu_row(MENU, 100)
120
```

Going **upwards** instead would let `row[b - cost]` already include this dish, so it could be taken
twice. That answers a different question, where each dish can be ordered any number of times: for
this menu it gives 122, two cakes and the scones.

## Try it

`best_menu` gives the score but not the dishes. Write `chosen_dishes(menu, budget)` that builds the
same 2-D table and then walks back from the bottom-right cell: if `table[i][b]` differs from
`table[i - 1][b]`, dish i was taken, so record it and subtract its cost from b.

Check your work: `chosen_dishes(MENU, 100)` gives the cake and the cheese board.

## Common mistakes

- **Sorting by value per euro and taking greedily.** That's right only when fractions are allowed.
- **Filling the single row upwards.** Each dish can then be used more than once.
- **Walking back through a single row.** The rebuild needs the full table, or a record of each choice.
- **Calling O(n × B) polynomial.** It grows with the budget's **value**, not with the input's length.

## Recap

- The 0/1 knapsack takes each item whole or not at all, within a capacity.
- Greedy by value per unit fails: 110 guests instead of 120 here.
- `table[i][b]` is the larger of skipping dish i and taking it.
- The table is O(n × B); one row filled right to left cuts space to O(B).
- Walking back through the full table rebuilds which items were chosen.

**You now know how to plan within a budget using a 2-D table.** Next, chapter 21 uses tables to
compare text: shared letters, typos and rising sequences.
