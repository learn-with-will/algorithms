---
slug: radix-and-bucket-sort
title: "Radix sort and bucket sort"
topic: distribution-sorts
kind: task
summary: "Radix sort orders numbers one digit at a time with stable passes; bucket sort spreads values over buckets. When each wins, and what Python's sort does."
goal: "Sort fixed-width numbers with LSD radix sort, sort evenly spread values with bucket sort, and choose the right sort for a job."
requires: [counting-sort]
aliases: [radix-sort-lsd-and-msd, bucket-sort-distribution, when-to-use-non-comparison-sorts]
tags: [sorting, radix-sort, bucket-sort, stable]
related: [counting-sort, sorting-in-python, quicksort]
---
## Why you need it

> **Key idea:** counting sort needs a **small** range; radix sort handles big numbers by going **digit by digit**.

Receipt numbers have six digits, from 100000 to 999999. Counting sort would need 900,000 counters.
But each single digit has only 10 values, and counting sort is perfect for that. **Radix sort**
sorts by one digit at a time, using a stable pass for each, and needs just 10 buckets per pass.
**Bucket sort** applies the same idea to values that are spread evenly over a range, such as
delivery distances.

## Radix sort, digit by digit

> **Key idea:** sort by the **last** digit first, and keep each pass **stable**.

LSD (least significant digit) radix sort starts with the ones digit, then the tens, then the
hundreds. Each pass groups the numbers by one digit and keeps the order of the pass before for equal
digits:

![Radix sort's three passes on seven receipts](images/radix-sort-passes.svg)

After the tens pass, 329 comes before 355 because their tens digits differ (2 and 5). After the
hundreds pass they share a group, and stability keeps 329 first. That's why each pass must be
stable: it keeps the work of the earlier passes.

```python
# radix_sort.py
def radix_sort(numbers: list[int]) -> list[int]:
    """LSD radix sort for whole numbers that are 0 or more."""
    if not numbers:
        return []
    place = 1
    while place <= max(numbers):
        buckets: list[list[int]] = [[] for _ in range(10)]
        for n in numbers:
            buckets[n // place % 10].append(n)  # the digit at this place
        numbers = [n for bucket in buckets for n in bucket]
        place *= 10
    return numbers
```

```python
>>> from radix_sort import radix_sort
>>> radix_sort([329, 457, 657, 839, 436, 720, 355])
[329, 355, 436, 457, 657, 720, 839]
```

Appending to a bucket keeps the order items arrived in, so each pass is stable. With d digits and
b = 10 buckets, there are d passes of O(n + b) each: **O(d × (n + b))**. For six-digit receipts that
is six passes, linear in n.

**MSD** (most significant digit) radix sort goes the other way: it splits by the first digit into 10
groups, then sorts each group by the next digit, recursively. It can stop as soon as a group has one
item, and it suits strings of different lengths, such as words in a dictionary.

## Is it faster in Python?

> **Key idea:** linear on paper isn't always faster in **Python**: `sorted()` runs in C.

```python
# receipts.py
import random
import time

from radix_sort import radix_sort

random.seed(11)
receipts = [random.randint(100_000, 999_999) for _ in range(1_000_000)]
start = time.perf_counter()
by_radix = radix_sort(receipts)
print(f"radix:    {time.perf_counter() - start:.3f} s")
start = time.perf_counter()
by_sorted = sorted(receipts)
print(f"sorted(): {time.perf_counter() - start:.3f} s")
print(by_radix == by_sorted)
```

`python receipts.py` prints something like:

```text
radix:    0.428 s
sorted(): 0.123 s
True
```

Six passes in Python lose to one O(n log n) sort in C. Radix sort earns its place in compiled code
and in places like databases sorting millions of fixed-width keys. Counting sort won in lesson 11.1
because it made one cheap pass over a range of 20; radix sort makes six, and each pass builds lists.

## Bucket sort

> **Key idea:** split the range into **n buckets**; evenly spread values put about **one** in each.

Delivery distances fall anywhere from 0 to 5 km, as decimals, so there are no digits to count. If
they're spread evenly, divide 0–5 km into n equal slices, drop each value into its slice, sort each
slice (most hold 0, 1 or 2 values), and join them:

```python
# bucket_sort.py
def bucket_sort(values: list[float], low: float, high: float) -> list[float]:
    """Sort values spread evenly between low (included) and high (excluded)."""
    n = len(values)
    buckets: list[list[float]] = [[] for _ in range(n)]
    for v in values:
        buckets[int((v - low) / (high - low) * n)].append(v)  # its share of the range
    result: list[float] = []
    for bucket in buckets:
        result.extend(sorted(bucket))  # buckets hold about 1 value each
    return result
```

```python
>>> from bucket_sort import bucket_sort
>>> bucket_sort([2.4, 0.8, 4.1, 1.5, 3.3, 0.2], 0, 5)
[0.2, 0.8, 1.5, 2.4, 3.3, 4.1]
```

On evenly spread values this is O(n) on average. If the values bunch up, say almost every delivery
is within 100 m, most of them land in one bucket, and the time becomes whatever sorting that bucket
costs. Bucket sort is only as good as your knowledge of how the values are spread.

## Choosing a sort

> **Key idea:** in Python, start with **`sorted()`**; reach for the others when the keys fit them.

| Situation | Sort | Time |
|---|---|---|
| anything, by default | `sorted()` / `list.sort()` | O(n log n), close to O(n) on nearly sorted data |
| whole-number keys with a small range k | counting sort | O(n + k) |
| fixed-width numbers or strings, in compiled code | radix sort | O(d × (n + b)) |
| values spread evenly over a known range | bucket sort | O(n) on average |
| one position, not a full sort | quickselect (lesson 10.3) | O(n) on average |

Python's own sort is **Timsort**, from lesson 9.1: it finds runs that are already in order,
extends short ones with insertion sort, and merges them. Since Python 3.11 it chooses which runs to
merge with a rule called **powersort**. It is stable, and it compares, so it can't beat
O(n log n) on shuffled data, but its C code and its use of existing order make it hard to beat
from Python.

## Try it

Radix sort only needs each pass to be stable, so any stable sort will do. Write
`radix_with_counting(numbers)` that does the passes with `counting_sort()` from lesson 11.1, using
the digit at each place as the key, with `top=9`.

Check your work: `radix_with_counting([329, 457, 657, 839, 436, 720, 355])` returns
`[329, 355, 436, 457, 657, 720, 839]`, and the result equals `sorted()` on 1,000 random receipts.

## Common mistakes

- **Using an unstable pass.** Later passes then scramble the order the earlier ones built.
- **Starting with the first digit in LSD radix sort.** LSD goes right to left; going left to right
  needs MSD's grouping.
- **Bucket sort on bunched data.** Most values land in one bucket, and the speed-up is gone.
- **Assuming linear means faster.** Measure; in Python, `sorted()` often wins.

## Recap

- LSD radix sort makes one stable pass per digit, from the last digit to the first.
- It takes O(d × (n + b)): linear in n for keys of fixed width.
- MSD radix sort splits by the first digit and recurses; it suits strings of different lengths.
- Bucket sort spreads values over n buckets: O(n) on average if they're spread evenly.
- Python's sort is Timsort with powersort merging: stable, comparing, and fast in practice.

**You now know the sorts that don't compare, and when they're worth it.** Next, chapter 12 builds a
heap, which keeps the smallest item ready at all times.
