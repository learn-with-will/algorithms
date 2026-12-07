---
slug: greedy-algorithms
title: "Greedy algorithms"
topic: greedy
kind: concept
summary: "A greedy algorithm takes the best-looking choice at each step and never goes back. See it make change and fill a bag of beans, and learn when it's safe."
goal: "Explain what makes an algorithm greedy, the greedy-choice property and an exchange argument, and solve the fractional knapsack greedily."
requires: [prims-algorithm, sorting-in-python]
aliases: [greedy-choice-property, fractional-knapsack-greedy]
tags: [greedy, design-techniques, knapsack]
related: [interval-scheduling, greedy-change-fails, dynamic-programming]
---
## Why you need it

> **Key idea:** a **greedy** algorithm makes the choice that looks best **right now** and never takes it back.

You've already used three greedy algorithms. Dijkstra's algorithm always finishes the closest place
next, Kruskal's takes the cheapest cable that doesn't close a loop, and Prim's adds the cheapest
cable to a new branch. Each one makes a local choice, keeps it, and moves on. That makes greedy
algorithms short and fast. The hard part is knowing when the local choice is also the right one for
the whole problem, and this chapter is about exactly that.

## Making change

> **Key idea:** to pay with the fewest euro coins, take the **largest coin that fits**, again and again.

The till gives change in euro coins. To pay 3.70 euros with as few coins as possible, take a 2-euro
coin, then 1 euro, then 50 cents, then 20 cents. Amounts are in cents so they stay whole numbers:

```python
# change.py
EURO_COINS = [200, 100, 50, 20, 10, 5, 2, 1]  # in cents, largest first


def make_change(amount: int, coins: list[int]) -> list[int]:
    """Greedy: always take the largest coin that still fits."""
    paid = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            amount -= coin
            paid.append(coin)
    return paid
```

```python
>>> from change import EURO_COINS, make_change
>>> make_change(370, EURO_COINS)
[200, 100, 50, 20]
>>> make_change(388, EURO_COINS)
[200, 100, 50, 20, 10, 5, 2, 1]
```

For euro coins this always gives the fewest coins. It isn't true for every set of coins, though:
lesson 19.4 shows a set where the same code pays too many.

## When greedy is right

> **Key idea:** greedy works when **some best answer starts with the greedy choice**, and what's left is a smaller copy of the problem.

Two things make a greedy algorithm correct:

- **The greedy-choice property.** Some best solution begins with the choice greedy makes.
- **Optimal substructure.** After that choice, the rest of a best solution is a best solution to
  the smaller problem that's left.

Together they mean greedy can take its choice and repeat on what's left without ever losing.

The usual way to show the first one is an **exchange argument**: take any best solution that does
**not** start with the greedy choice, swap a piece of it for the greedy choice, and show it gets no
worse. Then a best solution starting with the greedy choice exists. You saw one in lesson 18.2: swap
the cheapest cable across a split into any spanning tree, drop the cable it replaces, and the total
can't go up. If you can't find an exchange like that, don't trust greedy. Test it on small cases.

## The fractional knapsack

> **Key idea:** when you can take **part** of an item, fill up by the best **value per gram** first.

The café sells a 1,000-gram tasting bag, filled from the beans in stock. You may take part of any
kind, and you want the bag to be worth as much as possible. This is the **fractional knapsack**
problem: a knapsack with a weight limit, items with a weight and a value, and you may take
fractions.

Greedy works: sort by value per gram and take as much of the best kind as fits, then the next.

```python
# beans.py
type Beans = tuple[str, int, float]  # (name, grams in stock, price of all of it in euros)

STOCK: list[Beans] = [
    ("ethiopia", 400, 20.0), ("colombia", 600, 18.0), ("brazil", 500, 10.0), ("kenya", 300, 21.0),
]


def fill_bag(stock: list[Beans], capacity: int) -> tuple[float, list[tuple[str, int]]]:
    """Fractional knapsack: best value per gram first, and a part of the last kind."""
    value, taken = 0.0, []
    for name, grams, price in sorted(stock, key=lambda b: b[2] / b[1], reverse=True):
        if capacity == 0:
            break
        take = min(grams, capacity)
        value += price * take / grams
        taken.append((name, take))
        capacity -= take
    return value, taken
```

```python
>>> from beans import STOCK, fill_bag
>>> fill_bag(STOCK, 1000)
(50.0, [('kenya', 300), ('ethiopia', 400), ('colombia', 300)])
```

![Filling the bean bag](images/bean-bag.svg)

The exchange argument is short. If a bag holds some gram of a worse kind while a better kind is left
in stock, swap that gram for the better kind and the bag is worth more. So a best bag uses the
best kinds first. Sorting makes it **O(n log n)** for n kinds of bean.

If each kind must go in whole or not at all, the same greedy can give a poor answer. That's the
**0/1 knapsack**, and it needs dynamic programming (lesson 20.3).

## Common mistakes

- **Trusting greedy because it worked on one example.** It needs an argument, or tests against a
  slower method that's known to be right.
- **Using the greedy choice from one problem on another.** "Best value per gram" is right for the
  fractional knapsack and can be wrong for the 0/1 version.
- **Sorting by the wrong key.** Taking the biggest stock first fills the bag with all the colombia
  and 400 grams of brazil, worth only 26 euros.
- **Forgetting floating-point error with money.** Work in whole cents, as `make_change` does.

## Recap

- A greedy algorithm takes the best-looking choice at each step and never undoes it.
- It's correct when the greedy-choice property and optimal substructure hold.
- An exchange argument shows that swapping in the greedy choice never makes a best answer worse.
- Making change with euro coins and the fractional knapsack are both solved greedily.
- Dijkstra, Kruskal and Prim are greedy algorithms you've already met.

**You now know what greedy means and how to tell when it's safe.** Next, lesson 19.2 books the café's
back room greedily, and shows two sensible-looking orders that fail.
