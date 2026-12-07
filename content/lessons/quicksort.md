---
slug: quicksort
title: "Quicksort"
topic: quicksort-family
kind: task
summary: "Quicksort picks a pivot, moves smaller items to its left and the rest to its right, then sorts each side the same way. In place and O(n log n) on average."
goal: "Partition a list around a pivot with Lomuto's scheme, build quicksort from it, and compare its costs with merge sort."
requires: [merge-sort, recurrences]
aliases: [quicksort-recursion-and-base-cases, lomuto-partition-scheme]
tags: [sorting, quicksort, partition, divide-and-conquer]
related: [slow-quicksort, quickselect, merge-sort]
---
## Why you need it

> **Key idea:** quicksort does its work **before** the recursive calls; merge sort does it after.

Merge sort (lesson 9.3) splits a list blindly in half and does the real work when merging, which
needs extra memory. **Quicksort** turns that around. It first arranges the list so that every
small item is to the left of every big one, then sorts the two sides. Nothing needs merging
afterwards, and everything happens inside the original list. It is one of the most widely used
sorting algorithms, and its main idea, partitioning, is useful on its own (lesson 10.3).

## Partitioning around a pivot

> **Key idea:** to **partition**, pick a **pivot** and move every smaller item to its left.

Choose one item as the **pivot**; here, the last one. Walk through the others. Every item smaller
than the pivot is swapped into a growing block at the front. At the end, the pivot is swapped in
right after that block. It is now exactly where it belongs in the sorted list. This is **Lomuto's
partition scheme**:

```python
# quicksort.py
def partition(items: list[int], low: int, high: int) -> int:
    """Partition items[low..high] around items[high]; return the pivot's new position."""
    pivot = items[high]
    i = low  # items[low:i] are all smaller than the pivot
    for j in range(low, high):
        if items[j] < pivot:
            items[i], items[j] = items[j], items[i]
            i += 1
    items[i], items[high] = items[high], items[i]
    return i
```

```python
>>> from quicksort import partition
>>> sales = [52, 31, 47, 18, 66, 25, 40]
>>> partition(sales, 0, 6)
3
>>> sales
[31, 18, 25, 40, 66, 47, 52]
```

The three items left of position 3 are smaller than 40, and the three to its right are not. Neither
side is sorted yet, but 40 will never move again. Here is each swap:

![Seven sales figures partitioned around the last one, 40. 31, 18 and 25 are each swapped into a growing block at the front. Finally 40 swaps into position 3, with smaller items to its left and bigger ones to its right.](images/lomuto-partition.svg)

## Quicksort

> **Key idea:** partition, then **quicksort each side**; a range of 0 or 1 items is the base case.

```python
# quicksort.py (continued)
def quicksort(items: list[int], low: int = 0, high: int | None = None) -> None:
    """Sort items[low..high] in place."""
    if high is None:
        high = len(items) - 1
    if low >= high:
        return  # zero or one item: already sorted
    p = partition(items, low, high)
    quicksort(items, low, p - 1)
    quicksort(items, p + 1, high)
```

```python
>>> from quicksort import quicksort
>>> sales = [52, 31, 47, 18, 66, 25, 40]
>>> quicksort(sales)
>>> sales
[18, 25, 31, 40, 47, 52, 66]
```

Trust the recursive calls (lesson 7.1): after partitioning, the pivot is in place, so if each side
gets sorted, the whole list is sorted. The calls pass positions, not slices, so no lists are
copied.

## How fast it is

> **Key idea:** with pivots near the **middle**, quicksort is O(n log n), like merge sort.

When the pivot lands near the middle, each partition splits the range in about half. The
recursion tree then looks like merge sort's: about log₂ n levels, each doing O(n) work in total.
On shuffled data that is what happens on average, so quicksort is **O(n log n) on average**. On
1,000 shuffled totals, it makes 10,825 comparisons, against about 8,700 for merge sort and 243,835
for insertion sort (lesson 9.2).

| | merge sort | quicksort |
|---|---|---|
| average time | O(n log n) | O(n log n) |
| worst time | O(n log n) | O(n²), see lesson 10.2 |
| extra memory | O(n) for merging | O(log n) on average, for the call stack |
| stable | yes | no |

Quicksort is often faster in practice than its comparison count suggests: it works in place and
walks through memory in order, and computers are fast at that. It is **not stable**: swaps can carry
an item past an equal one. So when stability matters, use merge sort, or Python's sort.

## Try it

The heart of quicksort is useful on its own. Write `cheap_first(totals, limit)`, which moves every
total below `limit` to the front of the list, in place, and returns how many there are. Use the same
loop as `partition()`, without a pivot to place at the end.

Check your work: with `totals = [450, 320, 680, 360, 290]`, `cheap_first(totals, 400)` returns 3,
and the first three items are 320, 360 and 290 in some order.

## Common mistakes

- **Recursing on slices.** `quicksort(items[:p])` sorts a copy; pass `low` and `high` instead.
- **Including the pivot in a recursive call.** Use `p - 1` and `p + 1`; the pivot is already placed.
- **Expecting stability.** Quicksort can reorder equal items.
- **Forgetting the worst case.** A bad pivot every time makes it O(n²) (lesson 10.2).

## Recap

- Partitioning puts the pivot in its final place, smaller items left and the rest right.
- Lomuto's scheme walks once through the range with a growing block of smaller items.
- Quicksort partitions, then sorts each side; ranges of 0 or 1 items are already sorted.
- It is O(n log n) on average and works in place, but it is not stable.

**You now know how quicksort works.** Next, lesson 10.2 fixes a quicksort that crawls, and then
crashes, on orders that are already sorted.
