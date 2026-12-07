---
slug: monotonic-stacks
title: "Monotonic stacks"
topic: stacks-queues
kind: task
summary: "Keep a stack whose values stay in order, and every 'next bigger item' question is answered in one O(n) pass instead of O(n²) nested loops."
goal: "Find, for every day, how long until a better day, using a monotonic stack in O(n), and explain why it stays O(n)."
requires: [stacks, counting-steps]
aliases: [monotonic-stack-technique]
tags: [stacks, monotonic-stack, technique]
related: [stacks, two-pointers-and-sliding-windows, dynamic-arrays]
---
## Why you need it

> **Key idea:** the obvious answer checks **every later day** for every day: O(n²).

The café owner looks at daily sales and asks: "After each day, how many days did we wait until
sales were higher?" For day 0 the answer is 2, because 45 on day 2 beats 42. Day 7 gets 0, since
no later day exists:

| Day | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Sales | 42 | 38 | 45 | 40 | 39 | 47 | 44 | 50 |
| Days to wait | 2 | 1 | 3 | 2 | 1 | 2 | 1 | 0 |

The direct way is two nested loops: for each day, look forward until a bigger number appears. When
sales fall day after day, every day looks at every later day, and that is O(n²). This lesson
answers every day in one pass.

## Days that are still waiting

> **Key idea:** keep the days that have **no answer yet** on a stack.

Walk through the days in order. A day goes on the stack until a later day beats it. When today's
sales beat the day on top of the stack, that day has its answer: today minus that day. Pop it and
check the new top, because today may beat that one too.

Notice what this does to the stack. A day only stays on it if nothing since has beaten it, so the
sales of the waiting days never increase from bottom to top. A stack kept in order like this is a
**monotonic stack**.

```python
# wait.py
def days_until_better(sales: list[int]) -> list[int]:
    answer = [0] * len(sales)
    waiting: list[int] = []  # days with no better day yet
    for today, amount in enumerate(sales):
        while waiting and sales[waiting[-1]] < amount:
            day = waiting.pop()
            answer[day] = today - day
        waiting.append(today)
    return answer


def days_until_better_slow(sales: list[int]) -> list[int]:
    answer = [0] * len(sales)
    for day in range(len(sales)):
        for later in range(day + 1, len(sales)):
            if sales[later] > sales[day]:
                answer[day] = later - day
                break
    return answer
```

```python
>>> from wait import days_until_better, days_until_better_slow
>>> sales = [42, 38, 45, 40, 39, 47, 44, 50]
>>> days_until_better(sales)
[2, 1, 3, 2, 1, 2, 1, 0]
>>> days_until_better(sales) == days_until_better_slow(sales)
True
```

The stack stores day numbers, not sales, because the answer needs the distance between days.
Days left on the stack at the end never saw a better day, so they keep their answer of 0.

## Tracing the stack

> **Key idea:** one new day can **settle** several waiting days at once.

| Day | Sales | Popped (days waited) | Stack after |
|---|---|---|---|
| 0 | 42 | none | 0 |
| 1 | 38 | none | 0, 1 |
| 2 | 45 | day 1 (1), day 0 (2) | 2 |
| 3 | 40 | none | 2, 3 |
| 4 | 39 | none | 2, 3, 4 |
| 5 | 47 | day 4 (1), day 3 (2), day 2 (3) | 5 |
| 6 | 44 | none | 5, 6 |
| 7 | 50 | day 6 (1), day 5 (2) | 7 |

![Eight days of sales: 42, 38, 45, 40, 39, 47, 44, 50. On day 5, sales of 47 beat the waiting days 2, 3 and 4, which get answers 3, 2 and 1. The full answer row is 2, 1, 3, 2, 1, 2, 1, 0.](images/monotonic-stack-sales.svg)

On day 5 the stack holds days 2, 3 and 4, with sales 45, 40 and 39. 47 beats all of them, so they
all pop in one go.

## Why it is O(n)

> **Key idea:** every day is pushed **once** and popped at most once.

There is a `while` loop inside the `for` loop, so it can look like O(n²). Count the stack
operations instead of the loops. Each day is pushed exactly once, and once popped it never comes
back. So across the whole run there are at most n pushes and n pops: at most 2n operations, O(n)
in total. Some days do a lot of popping, but only because earlier days did none. That is the
amortized reasoning from lesson 3.2.

The difference is easy to measure when sales fall every day, the worst case for the nested loops:

```python
# compare.py
import time

from wait import days_until_better, days_until_better_slow

sales = list(range(5000, 0, -1))  # every day is worse than the day before
for find in (days_until_better_slow, days_until_better):
    start = time.perf_counter()
    find(sales)
    print(f"{find.__name__}: {time.perf_counter() - start:.4f} s")
```

`python compare.py` prints something like:

```text
days_until_better_slow: 0.2960 s
days_until_better: 0.0004 s
```

## Other questions it answers

> **Key idea:** flip the **comparison** and the same loop answers related questions.

| Question | The stack keeps values | Pop when today is |
|---|---|---|
| next day with higher sales | decreasing | higher |
| next day with lower sales | increasing | lower |

After the pops, the day left on top (if any) is the nearest earlier day that today did not beat.
That answers "previous day with sales at least as high" in the same pass.

## Try it

The café wants, for each day, how many days until sales were *lower*: a sign that a quiet spell is
coming.

1. Copy `days_until_better()` as `days_until_worse()`.
2. Change the one comparison so a day pops when today's sales are lower.

Check your work: for the eight days above, `days_until_worse(sales)` returns
`[1, 0, 1, 1, 0, 1, 0, 0]`.

## Common mistakes

- **Storing values instead of days.** You need the day number to work out the distance.
- **Using `if` instead of `while`.** One day can settle several waiting days, so keep popping.
- **Calling it O(n²) because of the nested loop.** Count pushes and pops: at most 2n.
- **Getting ties wrong.** Here a tie does not count as better, so the comparison is `<`, not `<=`.

## Recap

- "Next bigger item" questions take O(n²) with nested loops.
- A monotonic stack holds the items still waiting, kept in order, and answers them as they're beaten.
- Each item is pushed once and popped at most once, so the whole pass is O(n).
- Flip the comparison to find the next smaller item instead.

**You now know the monotonic stack technique, and chapter 5 is done.** Next, lesson 6.1 opens the
structure behind `dict` and `set`: the hash table.
