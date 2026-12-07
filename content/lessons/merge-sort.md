---
slug: merge-sort
title: "Merge sort"
topic: sorting
kind: task
summary: "Merging two sorted lists takes one pass. Merge sort splits a list in half, sorts each half the same way, and merges: O(n log n), stable, O(n) extra memory."
goal: "Merge two sorted lists in O(n), build merge sort by divide and conquer, and explain its O(n log n) time, stability and extra memory."
requires: [simple-sorts, recursion-and-loops]
aliases: [divide-and-conquer-paradigm, merge-step-mechanics, merge-sort-implementation, merge-sort-space-trade-off]
tags: [sorting, merge-sort, divide-and-conquer, recursion]
related: [recurrences, quicksort, sorting-in-python]
---
## Why you need it

> **Key idea:** combining two **sorted** lists is easy; that's the trick behind a fast sort.

The café has two branches, and each sends its sales for the day as a sorted list. The owner wants
one sorted list. You could join them and sort again, but there's a faster way that uses the fact
that both are already sorted. That same step, repeated, gives a sort that is O(n log n) instead of
the O(n²) of lesson 9.2.

## Merging two sorted lists

> **Key idea:** to **merge**, repeatedly take the smaller of the two front items.

Look at the front of each list. The smaller of the two is the smallest item overall, so it goes
next in the result. Move past it and repeat. When one list runs out, the rest of the other is
already in order:

```python
# merge_sort.py
def merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # on a tie, take from left: stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])  # one of these two is empty
    result.extend(right[j:])
    return result
```

```python
>>> from merge_sort import merge
>>> merge([12, 31, 47, 52], [18, 25, 40, 66])
[12, 18, 25, 31, 40, 47, 52, 66]
```

Every comparison moves one item into the result, so merging lists with n items in total takes
O(n) time.

## Divide and conquer

> **Key idea:** **divide and conquer** splits a problem, solves the parts the same way, and combines them.

Merging needs sorted halves. How do you sort each half? With the same method: split it, sort its
halves, and merge. The splitting stops at lists of one item, which are already sorted:

```python
# merge_sort.py (continued)
def merge_sort(items: list[int]) -> list[int]:
    if len(items) <= 1:
        return items  # base case: already sorted
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))
```

```python
>>> from merge_sort import merge_sort
>>> merge_sort([52, 31, 47, 18, 66, 25, 40, 12])
[12, 18, 25, 31, 40, 47, 52, 66]
```

This is lesson 7.1's recursion with two recursive calls. Trust them: if `merge_sort()` sorts each
half, `merge()` makes the whole sorted. Here is every level for eight sales figures:

![Eight sales figures split in half three times until each is on its own, then merged back in pairs, fours and finally all eight, giving 12, 18, 25, 31, 40, 47, 52, 66.](images/merge-sort-levels.svg)

## Why it's O(n log n)

> **Key idea:** about **log₂ n** levels of splitting, and each level merges n items in total.

Look at the picture level by level. Halving n items until each is alone takes about log₂ n levels:
3 for 8 items, 10 for 1,000. On every level the merges together handle all n items once, so each
level costs O(n). That gives O(n) × log₂ n = **O(n log n)** in every case, sorted input or not.
Lesson 9.4 turns this picture into a method you can reuse.

The recursion is only about log₂ n calls deep, so lesson 7.3's rule says recursion is fine here: 20
levels for a million items. The difference from O(n²) is huge:

```python
# race.py
import random
import time

from merge_sort import merge_sort
from simple_sorts import insertion_sort

random.seed(2)
totals = random.sample(range(100_000), 5000)
start = time.perf_counter()
insertion_sort(list(totals))
print(f"insertion_sort: {time.perf_counter() - start:.3f} s")
start = time.perf_counter()
merge_sort(totals)
print(f"merge_sort:     {time.perf_counter() - start:.3f} s")
```

`python race.py` prints something like:

```text
insertion_sort: 0.398 s
merge_sort:     0.006 s
```

`insertion_sort()` comes from lesson 9.2. On 5,000 shuffled totals, merge sort is about 60 times
faster, and the gap widens as n grows.

## Stability and memory

> **Key idea:** merge sort is **stable**, but it needs O(n) **extra** memory.

`merge()` takes from the left list on a tie, and the left list holds the items that came first. So
equal items keep their original order: merge sort is stable, like Python's own sort (lesson 9.1).

The cost is memory. Every merge builds a new list, so merge sort needs extra space in proportion to
n, on top of the input. Lesson 9.2's sorts work in place with O(1) extra. Python's own sort is a
merge sort too (lesson 9.1), and it also borrows temporary space for its merges. For merging
already-sorted lists in real code, `heapq.merge()` does it lazily, one item at a time.

## Try it

The café opens a third branch. Write `merge_all(lists)`, which merges any number of sorted lists by
merging them two at a time with `merge()`.

Check your work: `merge_all([[3, 9], [1, 10, 12], [5]])` returns `[1, 3, 5, 9, 10, 12]`, and
`merge_all([])` returns `[]`. More practice:
[LeetCode #23: Merge k Sorted Lists](https://learn-with-will.github.io/coding-problems/lesson/merge-k-sorted-lists)
asks for the same thing with linked lists.

## Common mistakes

- **Using `<` in the merge.** Equal items from the right then jump ahead, and the sort isn't stable.
- **Forgetting the leftovers.** When one list runs out, append the rest of the other.
- **No base case.** Lists of one item must be returned as they are.
- **Ignoring memory.** Merge sort needs O(n) extra space; that can matter for huge lists.

## Recap

- Merging two sorted lists takes the smaller front item each time: O(n).
- Merge sort splits, sorts each half recursively, and merges: divide and conquer.
- About log₂ n levels, each costing O(n): O(n log n) in every case.
- It is stable because ties are taken from the left.
- It needs O(n) extra memory for the merged lists.

**You now know merge sort.** Next, lesson 9.4 shows how to work out running times like this one
from the recursion itself.
