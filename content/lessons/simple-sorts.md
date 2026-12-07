---
slug: simple-sorts
title: "Simple sorts"
topic: sorting
kind: task
summary: "Selection, bubble and insertion sort are short and O(n²). Counting their comparisons shows why, and why insertion sort still matters on nearly sorted data."
goal: "Write selection, bubble and insertion sort, count their comparisons to see O(n²), and say when insertion sort is the right tool."
requires: [sorting-in-python, counting-steps]
aliases: [bubble-sort-mechanics, selection-sort-and-write-minimization, insertion-sort-and-online-processing]
tags: [sorting, selection-sort, bubble-sort, insertion-sort]
related: [sorting-in-python, merge-sort, counting-steps]
---
## Why you need it

> **Key idea:** the obvious ways to sort compare almost **every pair**: O(n²).

You'll rarely write a sort, but writing three simple ones shows what makes sorting expensive. It
also explains why Python's own sort still uses one of them, insertion sort, for small pieces of
work. All three sort a list of order totals in place, and count their comparisons so you can see
the cost.

## Selection sort

> **Key idea:** **selection sort** finds the smallest remaining item and swaps it into place.

Scan the whole list for the smallest item and swap it into position 0. Scan the rest for the next
smallest and swap it into position 1, and so on:

```python
# simple_sorts.py
def selection_sort(items: list[int]) -> int:
    """Sort items in place and return how many comparisons it took."""
    comparisons = 0
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            comparisons += 1
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return comparisons
```

It always makes n − 1 + n − 2 + … + 1 = n(n − 1)/2 comparisons, even on a sorted list. Its one
strength is that it makes at most n − 1 swaps. That matters only when writing an item is far more
expensive than comparing two.

## Bubble sort

> **Key idea:** **bubble sort** swaps neighbours that are out of order until none are.

Walk along the list, swapping each pair of neighbours that is in the wrong order. The biggest item
"bubbles" to the end. Repeat on the rest, and stop early if a whole pass makes no swaps:

```python
# simple_sorts.py (continued)
def bubble_sort(items: list[int]) -> int:
    comparisons = 0
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for j in range(end):
            comparisons += 1
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break  # a pass with no swaps: the list is sorted
    return comparisons
```

Bubble sort is famous because it is easy to explain, not because it is good. It makes as many
comparisons as selection sort on random data and far more swaps. Nobody uses it in real code.

## Insertion sort

> **Key idea:** **insertion sort** slides each item left into its place among the items before it.

This is how most people sort a hand of cards. The items to the left are already sorted. Take the
next one, shift the bigger ones one place right, and drop it into the gap:

```python
# simple_sorts.py (continued)
def insertion_sort(items: list[int]) -> int:
    comparisons = 0
    for i in range(1, len(items)):
        item = items[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if items[j] <= item:
                break
            items[j + 1] = items[j]  # shift the bigger item right
            j -= 1
        items[j + 1] = item
    return comparisons
```

![Five order totals being insertion sorted. Each row takes the next total and shifts bigger totals right until it fits, so the sorted part on the left grows by one each row, ending with 290, 320, 360, 450, 680.](images/insertion-sort-steps.svg)

Each item only moves as far as it needs to. On a list that is already nearly in order, most items
don't move at all, and insertion sort is close to O(n). It is also **online**: it can sort items as
they arrive, one at a time. And it is stable, because `<=` stops an item before it passes an equal
one.

## Counting comparisons

> **Key idea:** **counting** comparisons shows the O(n²) cost, and where insertion sort escapes it.

Run all three on 1,000 shuffled totals, and on 1,000 totals that are sorted apart from 10 swapped
neighbours:

```python
# compare.py
import random

from simple_sorts import bubble_sort, insertion_sort, selection_sort

random.seed(1)
shuffled = random.sample(range(100_000), 1000)
nearly = sorted(shuffled)
for k in range(0, 1000, 100):
    nearly[k], nearly[k + 1] = nearly[k + 1], nearly[k]  # 10 small slips

print(f"{'':16}{'shuffled':>9}{'nearly sorted':>15}")
for sort in [selection_sort, bubble_sort, insertion_sort]:
    a, b = list(shuffled), list(nearly)
    print(f"{sort.__name__:16}{sort(a):>9,}{sort(b):>15,}")
    assert a == b == sorted(shuffled)
```

`python compare.py` prints:

```text
                 shuffled  nearly sorted
selection_sort    499,500        499,500
bubble_sort       499,445          1,997
insertion_sort    243,835          1,008
```

On shuffled data all three are O(n²): about n²/2 comparisons, or n²/4 for insertion sort. Double n
and the work quadruples. On nearly sorted data, insertion sort needs about one comparison per
item. That is why CPython's sort uses a form of insertion sort to build sorted stretches of up to a
few dozen items: at that size it beats anything cleverer.

## Try it

Insertion sort's inner loop is useful on its own. A late order total must join a list that is
already sorted.

1. Write `add_in_order(totals, new)`, which appends `new` and then slides it left, as the inner loop
   of `insertion_sort()` does, until it is in place.
2. It should touch only the items bigger than `new`.

Check your work: with `totals = [290, 320, 450, 680]`, `add_in_order(totals, 360)` leaves
`[290, 320, 360, 450, 680]`, and then `add_in_order(totals, 700)` adds 700 at the end after a
single comparison.

## Common mistakes

- **Using bubble sort.** It is the slowest of the three; use `sorted()` in real code.
- **Calling insertion sort always slow.** It is O(n²) on shuffled data but close to O(n) on nearly sorted data.
- **Using `<` instead of `<=` in insertion sort.** Equal items then swap places and the sort is no longer stable.
- **Forgetting the early exit in bubble sort.** Without it, even a sorted list costs O(n²).

## Recap

- Selection sort picks the smallest remaining item each time: always n(n − 1)/2 comparisons, few swaps.
- Bubble sort swaps out-of-order neighbours; it is easy to explain and slow to run.
- Insertion sort slides each item into place: O(n²) on shuffled data, about O(n) when nearly sorted.
- Counting comparisons makes the growth visible: about n²/2, or n²/4 for insertion sort.
- Python's sort uses insertion sort for short stretches inside a smarter algorithm.

**You now know the simple sorts and their O(n²) cost.** Next, lesson 9.3 splits the list in half to
sort in O(n log n).
