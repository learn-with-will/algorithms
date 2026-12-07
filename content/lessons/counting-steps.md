---
slug: counting-steps
title: "Counting steps"
topic: running-time
kind: concept
summary: "Measure an algorithm by counting its basic steps as the input grows, not with a stopwatch. Linear search shows best, worst and average cases."
goal: "Count the steps an algorithm takes as its input grows, and tell its best, worst and average case apart."
requires: [what-is-an-algorithm]
aliases: [linear-search-and-sentinel-search]
tags: [running-time, linear-search, worst-case, steps]
related: [big-o-notation, growth-rates, binary-search]
---
## Why you need it

> **Key idea:** code that is fast on a **small** input can be slow on a big one.

The café keeps every order number of the day in a list, and the kiosk looks orders up when a
customer asks "is mine ready?". In testing, with 50 orders, each lookup was instant. On the first
busy Saturday, with tens of thousands of orders in the history, the screen started to lag.

Nothing in the code changed. The *input* grew. To predict that before it happens, you need a way
to describe how an algorithm's work grows with the size of its input. That is what this chapter
is about, and it starts with counting.

## Why not a stopwatch

> **Key idea:** a timing describes one **machine** on one day; a step count describes the algorithm.

You could time the lookup with `time.perf_counter()`, and sometimes you should (lesson 5.2 does).
But a time in milliseconds depends on things that have nothing to do with the algorithm:

- the computer: a laptop and a phone give very different numbers;
- whatever else is running at the same moment;
- the Python version, and whether the data is already in the processor's cache.

Worse, a timing on 50 orders tells you almost nothing about 50,000. So instead of timing, count
**steps**: the basic operations the algorithm performs. A step is something that takes roughly the
same time whatever the input size: comparing two numbers, adding, assigning a variable, reading
`items[i]`. Count how many steps run for an input of size **n**, and you get a description that
holds on every machine.

## Counting comparisons

> **Key idea:** for a search, the number of **comparisons** is the cost that grows.

Searching a list from the front until you find the target is called **linear search**. Here it is
with a counter added, tried on lists of growing size:

```python
# count.py
def find(orders: list[int], target: int) -> tuple[int, int]:
    """Return (position, comparisons); position is -1 if target is missing."""
    comparisons = 0
    for i, order in enumerate(orders):
        comparisons += 1
        if order == target:
            return i, comparisons
    return -1, comparisons


for n in [10, 100, 1_000, 10_000]:
    orders = list(range(1001, 1001 + n))
    best = find(orders, orders[0])[1]
    worst = find(orders, -1)[1]
    average = sum(find(orders, t)[1] for t in orders) / n
    print(f"n = {n:>6}: best {best}, average {average:>7}, worst {worst:>6}")
```

`python count.py` prints:

```text
n =     10: best 1, average     5.5, worst     10
n =    100: best 1, average    50.5, worst    100
n =   1000: best 1, average   500.5, worst   1000
n =  10000: best 1, average  5000.5, worst  10000
```

`orders[0]` is the first order, so it is found after one comparison. `-1` is never an order
number, so searching for it checks every order. The average is taken over searching for each
order once.

Read the table by columns. The best case never changes. The worst case grows exactly like n:
ten times more orders, ten times more comparisons. The average is (n + 1) / 2, also growing like n.

## Best, worst and average case

> **Key idea:** the **worst case** is the promise you can rely on.

The same algorithm on the same size of input can take very different numbers of steps:

- **Best case:** the cheapest instance of size n. Here, the target is first: 1 comparison.
- **Worst case:** the most expensive instance of size n. Here, the target is last or missing:
  n comparisons.
- **Average case:** the expected count over some assumption about the inputs. Here, if every
  order is equally likely to be searched for: (n + 1) / 2 comparisons.

The worst case is the one people quote most, because it is a guarantee: no customer waits longer
than that. The best case is rarely useful ("instant, if you're lucky"). The average case is often
what you experience, but only if its assumption matches reality. If customers mostly ask about
their *latest* order, which sits at the end of the list, the real average is near the worst case.

> **You might think:** a clever trick that halves the comparisons makes linear search scale better.
>
> **Actually:** an old trick puts the target at the end of the list as a *sentinel*. Then the loop
> doesn't also have to check for the end, which saves a little work per step. The count still grows
> like n. Only a different algorithm changes the growth, such as binary search (lesson 8.1), which
> needs a sorted list.

## Hidden loops

> **Key idea:** one line of Python can hide **n** steps.

`find()` shows its loop. Much Python code hides it:

| Code | What it does on a list of n items | Steps |
|---|---|---|
| `orders[5]` | reads one slot | 1 |
| `target in orders` | linear search | up to n |
| `orders.index(target)` | linear search | up to n |
| `min(orders)`, `sum(orders)` | looks at every item | n |
| `sorted(orders)` | sorts | more than n (chapter 9) |

So a loop that runs `in` on a list for each of n orders does up to n × n steps, even though only
one loop is visible. When you count steps, count the work inside each call, not the lines.

## Common mistakes

- **Testing speed only on small inputs.** Everything is fast with 50 items. Try 10,000 and
  100,000, or count steps and see how they grow.
- **Quoting the best case.** "It finds the order in one step" is true only for the first order.
  State the worst case unless you have a reason not to.
- **Treating `in` on a list as one step.** It is a loop. On a long list inside another loop, it
  is often the reason a program is slow.

## Recap

- Count basic steps as a function of the input size n, not milliseconds.
- Linear search makes 1 comparison in the best case, n in the worst, (n + 1) / 2 on average.
- The worst case is a guarantee, so it is the one usually quoted.
- Built-ins such as `in`, `index`, `min` and `sorted` hide loops; count their steps too.

**You now know how to count an algorithm's steps.** Next, lesson 2.2 gives you a short way to write how
those counts grow.
