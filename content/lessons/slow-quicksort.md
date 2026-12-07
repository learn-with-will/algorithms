---
slug: slow-quicksort
title: "A quicksort that slows to a crawl"
topic: quicksort-family
kind: troubleshoot
summary: "Quicksort is fast on shuffled orders but crawls on sorted ones, then crashes with RecursionError: the pivot is always the biggest item. Random pivots fix it."
goal: "Explain why a fixed pivot makes quicksort O(n²) on sorted data, and fix it with random pivots, better partitions and smaller-side-first recursion."
requires: [quicksort, call-stack]
aliases: [quicksort-worst-case-mitigation, hoare-partition-scheme]
tags: [fix-it, quicksort, worst-case, partition]
related: [quicksort, quickselect, recurrences]
---
## What you see

> **Key idea:** the quicksort is quick on **shuffled** totals and slow on **sorted** ones.

The kitchen screen sorts the day's order totals with the quicksort from lesson 10.1. In testing,
with shuffled totals, it was fast. In the café, orders often arrive already in order, and it
isn't:

```python
# kitchen_sort.py
import random
import time

from quicksort import quicksort

random.seed(3)
for label, totals in [("shuffled", random.sample(range(100_000), 900)),
                      ("already sorted", list(range(900))),
                      ("already sorted", list(range(2000)))]:
    start = time.perf_counter()
    quicksort(totals)
    print(f"{len(totals)} {label}: {time.perf_counter() - start:.4f} s")
```

`python kitchen_sort.py` prints something like:

```text
900 shuffled: 0.0004 s
900 already sorted: 0.0172 s
Traceback (most recent call last):
...
RecursionError: maximum recursion depth exceeded
```

The same 900 totals take about 40 times longer when they arrive sorted. With 2,000 sorted totals,
the program crashes. A list where every total is the same, like a day of one-price specials, is
slow too.

## Why it happens

> **Key idea:** on sorted data, the last item is always the **biggest**, so every split is lopsided.

The pivot is the last item of the range. In a sorted list, that's the largest one. Partitioning
then puts every other item on its left and none on its right. The next call gets n − 1 items, and
its pivot is again the largest, and so on.

Instead of halving, each level shrinks the range by just one. That is the recurrence T(n) = T(n − 1)
+ n from lesson 9.4: n + (n − 1) + … + 1, about n²/2 comparisons, so O(n²). The recursion is also n
calls deep, and 2,000 calls passes Python's limit of 1,000 (lesson 7.2).

A list of equal totals fails the same way. Lomuto's partition only moves items that are *smaller*
than the pivot, so every equal item stays on one side, and the split is lopsided again.

> **You might think:** O(n²) only happens on unusual, unlucky input.
>
> **Actually:** with a fixed pivot it happens on the most ordinary input there is: data that's
> already sorted, sorted backwards, or full of repeats.

## How to fix it

> **Key idea:** choose pivots **randomly**, keep equal items together, and **recurse** on the smaller side.

Four standard fixes, often used together:

1. **A random pivot.** Pick the pivot at random from the range. No input order is bad any more;
   only bad luck is, and a long run of bad luck is so unlikely that the expected time is O(n log n)
   for every input.
2. **Hoare's partition.** Two indexes walk in from both ends and swap pairs that are on the wrong
   sides. It does about three times fewer swaps than Lomuto's on average, and it spreads equal
   items over both sides.
3. **A three-way partition.** Split into smaller, equal and bigger. The equal block is already in
   place and is never touched again, so a list of repeats takes one pass.
4. **Smaller side first.** Recurse on the smaller side and loop on the bigger one. The smaller side
   is at most half the range, so the recursion is never more than about log₂ n calls deep.

This version combines fixes 1, 3 and 4:

```python
# quicksort_fixed.py
import random

def quicksort(items: list[int], low: int = 0, high: int | None = None) -> None:
    if high is None:
        high = len(items) - 1
    while low < high:
        pivot = items[random.randint(low, high)]  # fix 1: a random pivot
        lt, i, gt = low, low, high  # fix 3: a three-way partition
        while i <= gt:
            if items[i] < pivot:
                items[lt], items[i] = items[i], items[lt]
                lt += 1
                i += 1
            elif items[i] > pivot:
                items[i], items[gt] = items[gt], items[i]
                gt -= 1
            else:
                i += 1
        if lt - low < high - gt:  # fix 4: recurse on the smaller side, loop on the bigger
            quicksort(items, low, lt - 1)
            low = gt + 1
        else:
            quicksort(items, gt + 1, high)
            high = lt - 1
```

After the inner loop, `items[low:lt]` is smaller than the pivot, `items[lt:gt + 1]` equals it and
`items[gt + 1:high + 1]` is bigger. Only the outer two parts still need sorting:

```python
# kitchen_sort_fixed.py
import random
import time

from quicksort_fixed import quicksort

random.seed(3)
for label, totals in [("shuffled", random.sample(range(1_000_000), 100_000)),
                      ("already sorted", list(range(100_000))),
                      ("all equal", [350] * 100_000)]:
    start = time.perf_counter()
    quicksort(totals)
    print(f"{len(totals):,} {label}: {time.perf_counter() - start:.3f} s")
```

`python kitchen_sort_fixed.py` prints something like:

```text
100,000 shuffled: 0.164 s
100,000 already sorted: 0.150 s
100,000 all equal: 0.004 s
```

Fifty times more sorted totals than the version that crashed, sorted in a fraction of a second. For
completeness, here is Hoare's partition (fix 2) with a middle pivot, which also handles sorted
input well:

```python
# hoare.py
def hoare_partition(items: list[int], low: int, high: int) -> int:
    pivot = items[(low + high) // 2]
    i, j = low - 1, high + 1
    while True:
        i += 1
        while items[i] < pivot:
            i += 1
        j -= 1
        while items[j] > pivot:
            j -= 1
        if i >= j:
            return j  # items[low..j] <= pivot <= items[j+1..high]
        items[i], items[j] = items[j], items[i]


def quicksort_hoare(items: list[int], low: int = 0, high: int | None = None) -> None:
    if high is None:
        high = len(items) - 1
    if low < high:
        p = hoare_partition(items, low, high)
        quicksort_hoare(items, low, p)  # p is included: Hoare doesn't place the pivot
        quicksort_hoare(items, p + 1, high)
```

```python
>>> from hoare import quicksort_hoare
>>> totals = list(range(3000))
>>> quicksort_hoare(totals)
>>> totals == list(range(3000))
True
```

In everyday code, none of this is needed: `sorted()` is not a quicksort, and it is at its fastest on
sorted input (lesson 9.1).

## Recap

- A fixed pivot makes quicksort O(n²) on sorted, reversed or repeated data, and n calls deep.
- On sorted data the last item is the biggest, so each split removes only one item.
- Random pivots make every input O(n log n) expected.
- Hoare's partition swaps less and splits equal items; a three-way partition sets them aside.
- Recursing on the smaller side keeps the depth to about log₂ n.

**You now know how to keep quicksort fast on any input.** Next, lesson 10.3 uses partitioning to find
a median without sorting.
