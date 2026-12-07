---
slug: two-pointers-and-sliding-windows
title: "Two pointers and sliding windows"
topic: arrays-and-lists
kind: task
summary: "Two indexes walking a list can replace a loop inside a loop: pointers from both ends find pairs in a sorted list, and a sliding window sums ranges in O(n)."
goal: "Find a pair with a given sum in a sorted list with two pointers, and the best range of k items with a sliding window, both in O(n)."
requires: [arrays, big-o-notation]
aliases: []
tags: [two-pointers, sliding-window, technique, lists]
related: [arrays, binary-search, solving-new-problems]
---
## Why you need it

> **Key idea:** many O(n²) "check every pair" loops become O(n) with **two indexes** that only move forward.

A customer has a €6.50 gift card and wants two drinks that use it up exactly. The obvious way is to
try every pair of drinks: for 7 drinks that's 21 pairs, for 1,000 it's 499,500. The café also
wants to know its busiest half hour, and the obvious way adds up every 30-minute stretch from
scratch.

Both problems have a faster answer that uses two indexes into the list, moving in a clever order.
These two techniques, **two pointers** and **sliding windows**, appear again and again in real
code and in coding interviews.

## Two pointers

> **Key idea:** in a **sorted** list, the sum of the two ends tells you which end to move.

Put the drink prices in order, in cents. Start one index, `left`, at the cheapest drink and
another, `right`, at the dearest. Add the two prices:

- equal to the target: you've found the pair;
- too small: the left drink can't be part of any pair, because even the dearest partner is too
  cheap, so move `left` one step right;
- too big: the right drink is too expensive even with the cheapest partner, so move `right` one
  step left.

Each step rules out one drink for good, so the indexes meet after at most n − 1 steps:

![Seven sorted prices from 1.80 to 4.80 with left and right pointers. Six steps: 6.60 too big so right moves; 6.00 too small so left moves; 6.40 too small, left moves; 6.70 too big, right moves; 6.00 too small, left moves; 3.00 plus 3.50 is 6.50, found.](images/two-pointers-gift-card.svg)

```python
# gift_card.py
def pair_for(prices: list[int], target: int) -> tuple[int, int] | None:
    """prices must be sorted. Return two prices that add up to target, or None."""
    left, right = 0, len(prices) - 1
    while left < right:
        total = prices[left] + prices[right]
        if total == target:
            return prices[left], prices[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None


prices = [180, 220, 250, 300, 350, 420, 480]
print(pair_for(prices, 650))
print(pair_for(prices, 1000))
```

`python gift_card.py` prints:

```text
(300, 350)
None
```

The loop runs at most n − 1 times, so this is **O(n)**, against O(n²) for every pair. If the
prices aren't sorted yet, sorting them first costs O(n log n) (chapter 9), which is still far
better than O(n²).

> **You might think:** two pointers work on any list.
>
> **Actually:** the "too small, so move left" step is only safe because the list is sorted. On an
> unsorted list, moving `left` could skip the answer. Without sorting, use a set of prices seen so
> far (lesson 6.1).

## Sliding windows

> **Key idea:** to sum the next range, **add** the item that enters and **subtract** the one that leaves.

The kiosk counts orders in 10-minute slots from 8:00. The busiest half hour is the best run of 3
neighbouring slots. Adding up every run from scratch costs k additions per run: O(n · k). But
neighbouring runs share all but two slots. Slide a **window** one slot right, and the new sum is
the old sum plus the slot that came in minus the slot that dropped out:

![Twelve slots of order counts 3, 5, 2, 8, 6, 4, 7, 9, 3, 1, 2, 4. A window of three slots slides right: 3 plus 5 plus 2 is 10; then plus 8 minus 3 is 15; then plus 6 minus 5 is 16; and so on until 4 plus 7 plus 9 is 20, the best.](images/sliding-window-sales.svg)

```python
# busiest.py
def busiest(sales: list[int], k: int) -> tuple[int, int]:
    """Return (start slot, total) of the k neighbouring slots with the most sales."""
    window = sum(sales[:k])
    best, best_start = window, 0
    for i in range(k, len(sales)):
        window += sales[i] - sales[i - k]
        if window > best:
            best, best_start = window, i - k + 1
    return best_start, best


sales = [3, 5, 2, 8, 6, 4, 7, 9, 3, 1, 2, 4]  # orders per 10 minutes from 8:00
start, total = busiest(sales, 3)
minutes = 8 * 60 + start * 10
print(f"busiest half hour starts at {minutes // 60}:{minutes % 60:02d}, {total} orders")
```

`python busiest.py` prints:

```text
busiest half hour starts at 8:50, 20 orders
```

The first window costs k additions; every slide after that costs two. That's O(n) in total, and
it no longer depends on k. The function assumes 1 ≤ k ≤ `len(sales)`; with k = 0 the "best"
window would be empty.

Windows don't have to keep a fixed size. In a *variable* window, the right edge moves forward to
take in items and the left edge moves forward to drop them. That answers questions like "the
shortest stretch of slots with at least 30 orders". Both edges only move forward, so it stays O(n). The
Coding Problems course works through one in
[LeetCode #3: Longest Substring Without Repeating Characters](https://learn-with-will.github.io/coding-problems/lesson/longest-substring-without-repeating-characters).

## When they apply

> **Key idea:** look for **order** (sorted values) or **neighbours** (a range of consecutive items).

| Clue in the problem | Technique |
|---|---|
| a pair or triple in a sorted list with some sum | two pointers from both ends |
| the best range of exactly k consecutive items | fixed-size sliding window |
| the shortest or longest range with some property | variable-size window |

Both techniques work because each index only moves one way, so together they take at most about
2n steps. More practice: [LeetCode #1: Two Sum](https://learn-with-will.github.io/coding-problems/lesson/two-sum)
(unsorted, so it uses a dict) and
[LeetCode #11: Container With Most Water](https://learn-with-will.github.io/coding-problems/lesson/container-with-most-water)
(two pointers).

## Try it

1. Change `busiest.py` to find the busiest **hour** (6 slots) instead of half hour.
2. Write `busiest_slow(sales, k)` that sums every window from scratch with `sum(sales[i:i + k])`,
   and check that both functions agree for every k from 1 to 12.

Check your work: the busiest hour starts at 8:30, with 37 orders.

## Common mistakes

- **Two pointers on unsorted data.** Sort first, or use a set or dict instead.
- **Off-by-one at the window's edges.** The slot leaving the window is `sales[i - k]`, not
  `sales[i - k + 1]`. Test every k against the slow version.
- **Re-summing the window with `sum()` inside the loop.** That brings back O(n · k).

## Recap

- Two pointers from both ends of a sorted list find a pair with a given sum in O(n).
- Each step rules out one item for good, which is why the pointers never need to go back.
- A sliding window updates its sum with one addition and one subtraction per step: O(n).
- Variable-size windows move both edges forward only, so they stay O(n) too.

**You now know two techniques that turn pair-checking into a single pass.** Next, chapter 4 builds
a different kind of list, the linked list, starting with lesson 4.1.
