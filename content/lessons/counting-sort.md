---
slug: counting-sort
title: "Counting sort"
topic: distribution-sorts
kind: task
summary: "No sort that compares items can beat about n log₂ n comparisons. Counting sort doesn't compare: it counts each key, in O(n + k) for keys from 0 to k."
goal: "Explain why comparison sorts need about n log n comparisons, and sort whole-number keys in O(n + k) with a stable counting sort."
requires: [merge-sort, quicksort]
aliases: [comparison-sort-lower-bound, counting-sort-algorithm]
tags: [sorting, counting-sort, lower-bound, stable]
related: [radix-and-bucket-sort, sorting-in-python, merge-sort]
---
## Why you need it

> **Key idea:** merge sort and quicksort have hit a **limit**; going past it means not comparing at all.

Every sort so far works by comparing two items and acting on the answer. The best of them take
O(n log n), and no amount of cleverness will beat that while they keep comparing. But the café's
orders carry a table number from 1 to 20, and you can sort by that without a single comparison:
count how many orders each table has, then lay them out. That is **counting sort**, and it runs in
O(n + k) for keys from 0 to k.

## The n log n limit

> **Key idea:** each comparison has **two** answers, so it can at most halve the orders still possible.

Three items a, b and c can be in 6 orders. A sort must find out which one it was given, and each
comparison is a yes/no question. Draw every question a sort might ask as a tree, and each possible
input follows one path down to a leaf that names its order:

![The decision tree for sorting three items](images/sort-decision-tree.svg)

The tree needs a leaf for each of the 6 orders. With 2 levels of questions there are at most 4
leaves, too few, so some input needs 3 comparisons. In general, n items have n! orders (n × (n − 1)
× … × 1), and k yes/no questions can tell apart at most 2ᵏ of them. So the worst case needs at least
log₂(n!) comparisons:

```python
# lower_bound.py
import math

print(f"{'n':>4} {'orders (n!)':>12} {'comparisons needed':>19} {'n log2 n':>9}")
for n in (3, 5, 10, 20, 100):
    orders = math.factorial(n)
    shown = f"{orders:,}" if orders < 10**7 else f"{orders:.1e}"
    needed = math.ceil(math.log2(orders))
    print(f"{n:>4} {shown:>12} {needed:>19} {round(n * math.log2(n)):>9}")
```

`python lower_bound.py` prints:

```text
   n  orders (n!)  comparisons needed  n log2 n
   3            6                   3         5
   5          120                   7        12
  10    3,628,800                  22        33
  20      2.4e+18                  62        86
 100     9.3e+157                 525       664
```

The needed count grows like n log₂ n (it is about n log₂ n − 1.44n), so **no comparison sort can be
faster than O(n log n) in the worst case**. Merge sort already reaches that limit.

> **You might think:** a cleverer comparison sort could one day get to O(n).
> **Actually:** the limit counts questions, not code. Only a sort that learns more than yes or no
> from each step, such as reading a key's value directly, can beat it.

## Counting the keys

> **Key idea:** when keys are **small whole numbers**, count each one, then write them out in order.

Table numbers go from 1 to 20. Make a list of 21 counters, add one for each order's table, then
write each table number out as many times as it was counted:

```python
# table_sort.py
import random
import time


def count_tables(tables: list[int], top: int) -> list[int]:
    counts = [0] * (top + 1)
    for table in tables:
        counts[table] += 1
    result: list[int] = []
    for table, count in enumerate(counts):
        result.extend([table] * count)
    return result


random.seed(11)
tables = [random.randint(1, 20) for _ in range(1_000_000)]
start = time.perf_counter()
by_counting = count_tables(tables, 20)
print(f"counting: {time.perf_counter() - start:.3f} s")
start = time.perf_counter()
by_sorted = sorted(tables)
print(f"sorted(): {time.perf_counter() - start:.3f} s")
print(by_counting == by_sorted)
```

`python table_sort.py` prints something like:

```text
counting: 0.023 s
sorted(): 0.049 s
True
```

One pass counts n keys, one pass over k + 1 counters writes them out: **O(n + k)**. Here that beats
Python's C-coded sort by about half, even in Python, because 20 is tiny next to a million.

## The stable version

> **Key idea:** turn counts into **starting positions**, then place each item in input order.

Writing out bare numbers loses the orders themselves. To sort whole orders by table and keep orders
for the same table in their original order (lesson 9.1's **stable** sort), work out where each
table's block starts, then drop each order into the next free slot of its block:

```python
# counting_sort.py
from collections.abc import Callable


def counting_sort[T](items: list[T], key: Callable[[T], int], top: int) -> list[T]:
    """Stable sort of items by key(item), a whole number from 0 to top."""
    counts = [0] * (top + 1)
    for item in items:
        counts[key(item)] += 1
    starts = [0] * (top + 1)  # where each key's block begins in the result
    total = 0
    for k in range(top + 1):
        starts[k] = total
        total += counts[k]
    result = list(items)  # the right length; every slot is overwritten below
    for item in items:
        k = key(item)
        result[starts[k]] = item
        starts[k] += 1
    return result
```

```python
>>> from counting_sort import counting_sort
>>> orders = [(4, "Ana"), (2, "Ben"), (4, "Cai"), (1, "Dee"), (2, "Eli")]
>>> counting_sort(orders, key=lambda order: order[0], top=20)
[(1, 'Dee'), (2, 'Ben'), (2, 'Eli'), (4, 'Ana'), (4, 'Cai')]
```

Ben's order came before Eli's, and still does. Stability is what makes counting sort useful as a
building block: lesson 11.2's radix sort depends on it.

The catch is k. Counting sort needs k + 1 counters, so it suits keys with a small range: table
numbers, ratings from 1 to 5, hours of the day. Sorting order totals in cents from 0 to 10,000,000
would need ten million counters for a few hundred orders.

## Try it

Customers rate the café from 1 to 5 stars. Using `counting_sort()`, write
`best_first(reviews)`, which sorts `(name, stars)` pairs with the highest rating first and keeps
reviews with the same rating in their original order.

Hint: the key must be a whole number from 0 to `top`, with 0 for the reviews that should come first.

Check your work: `best_first([("Ana", 4), ("Ben", 5), ("Cai", 3), ("Dee", 5)])` returns
`[('Ben', 5), ('Dee', 5), ('Ana', 4), ('Cai', 3)]`.

## Common mistakes

- **Using counting sort on a wide range.** If k is far bigger than n, the counters cost more than the
  sort saves.
- **Negative keys.** A list can't have a counter at position −3; subtract the smallest key first.
- **Writing out counts when you need the items.** Counting bare numbers drops everything else about
  each order; use the stable version.
- **Thinking the n log n limit applies to every sort.** It applies only to sorts that compare.

## Recap

- n items have n! possible orders, and each comparison can at most halve them.
- So any comparison sort needs about n log₂ n comparisons in the worst case: O(n log n) is the limit.
- Counting sort counts each key and never compares: O(n + k) for keys from 0 to k.
- Turning counts into starting positions gives a stable counting sort that moves whole items.
- It pays off only when the range of keys, k, is small.

**You now know why comparison sorts stop at n log n and how counting sort gets past it.** Next,
lesson 11.2 sorts six-digit receipt numbers one digit at a time.
