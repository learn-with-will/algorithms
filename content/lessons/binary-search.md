---
slug: binary-search
title: "Binary search"
topic: searching
kind: task
summary: "In a sorted list, check the middle and drop the half that can't hold the target. Each step halves the search: 10 steps for 1,000 items, 20 for a million."
goal: "Write binary search with low, high and mid, explain the invariant that keeps it correct, and show it takes O(log n) steps."
requires: [growth-rates, arrays]
aliases: [binary-search-algorithm]
tags: [searching, binary-search, logarithms]
related: [endless-binary-search, bisect-module, binary-search-on-answers]
---
## Why you need it

> **Key idea:** in **sorted** data, one comparison can rule out half of what's left.

The café's supplier sends a price list of 1,000 items, sorted from cheapest to dearest. To find
where a price appears, a loop from the start (lesson 2.1) may need all 1,000 comparisons.

You already know a faster way from paper dictionaries. Open one in the middle: the word you want is
either on that page, before it or after it. Each look halves what's left. On a sorted list this is
**binary search**, and it needs about 10 comparisons for 1,000 items.

## Halving the search

> **Key idea:** keep two ends, **low** and **high**, and look at the item in the middle.

The target, if it's there at all, lies somewhere from position `low` to position `high`. Look at the
item at `mid`, halfway between them. If it's the target, you're done. If it's too small, the target
must be to its right, so move `low` past it. If it's too big, move `high` below it:

```python
# search.py
def binary_search(prices: list[int], target: int) -> int | None:
    """Return the position of target in the sorted list prices, or None."""
    low, high = 0, len(prices) - 1
    while low <= high:
        mid = (low + high) // 2
        if prices[mid] == target:
            return mid
        if prices[mid] < target:
            low = mid + 1  # target can only be to the right of mid
        else:
            high = mid - 1  # target can only be to the left of mid
    return None
```

```python
>>> from search import binary_search
>>> prices = [120, 150, 180, 210, 250, 280, 300, 320, 340, 360, 390, 420, 450, 480, 520]
>>> binary_search(prices, 390)
10
>>> binary_search(prices, 400) is None
True
```

Here is the search for 390 step by step. Each row is one turn of the loop:

![Fifteen sorted prices from 120 to 520. Step 1: low 0, high 14, mid 7 holds 320, too small. Step 2: low 8, high 14, mid 11 holds 420, too big. Step 3: low 8, high 10, mid 9 holds 360, too small. Step 4: low 10, high 10, mid 10 holds 390, found.](images/binary-search-steps.svg)

Four comparisons instead of eleven. When the range is empty (`low` has passed `high`), the target
isn't there.

## The invariant

> **Key idea:** one **loop invariant** (lesson 1.2) keeps every line of the search honest.

Binary search is short but famously easy to get wrong. The way to get it right is to state one fact
that is true on every turn of the loop, and make every line keep it true:

**If the target is in the list, it is somewhere in `prices[low]` to `prices[high]`.**

At the start the range is the whole list, so it's true. `low = mid + 1` only happens when
`prices[mid]` is too small. Every item from `low` to `mid` is then too small too, because the list
is sorted, so the fact stays true. The same reasoning covers `high = mid - 1`.

The loop also always makes progress: `mid` itself is left out every time, so the range shrinks by at
least one and the loop must end. When it ends with nothing left, the invariant says the target was
never there. Lesson 8.2 shows what goes wrong when a line breaks the invariant.

## Why it's O(log n)

> **Key idea:** halving n until one item is left takes about **log₂ n** steps.

Each step throws away about half of the range. Starting from n items, after k steps about n ÷ 2ᵏ are
left, and the search stops when that reaches one. So k is about log₂ n (lesson 2.3). This script
counts the most steps any search takes, for 1,000 and 1,000,000 sorted prices:

```python
# steps.py
def steps_to_search(prices: list[int], target: int) -> int:
    low, high = 0, len(prices) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if prices[mid] == target:
            break
        if prices[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return steps


for n in [1_000, 1_000_000]:
    prices = list(range(0, 2 * n, 2))  # n sorted prices: 0, 2, 4, ...
    worst = max(steps_to_search(prices, t) for t in range(-1, 2 * n, 7))
    print(f"{n:>9} prices: at most {worst} steps")
```

`python steps.py` prints:

```text
     1000 prices: at most 10 steps
  1000000 prices: at most 20 steps
```

A thousand times more prices costs only ten more steps. A list scan would need up to a thousand
times more.

> **You might think:** binary search works on any list.
>
> **Actually:** it needs **sorted** data. On an unsorted list it gives wrong answers without any
> error. Sorting first costs O(n log n) (chapter 9), so it pays off when you search many times.

## Try it

Write `count_cheaper(prices, limit)`, which returns how many prices are below `limit`, using a
binary search rather than a loop over every price.

1. Search for the first position whose price is **at least** `limit`. That position is the answer.
2. Keep the range `low` to `high` with `high` starting at `len(prices)`, and loop while `low < high`.
3. If `prices[mid] < limit`, the answer is to the right: `low = mid + 1`. Otherwise `high = mid`.

Check your work: with the fifteen prices above, `count_cheaper(prices, 300)` returns 6,
`count_cheaper(prices, 100)` returns 0 and `count_cheaper(prices, 999)` returns 15. More practice:
[LeetCode #35: Search Insert Position](https://learn-with-will.github.io/coding-problems/lesson/search-insert-position)
asks for exactly this position.

## Common mistakes

- **Searching unsorted data.** Binary search silently gives wrong answers.
- **Forgetting the empty range.** The loop runs while `low <= high`; when it stops, report "not found".
- **Writing `low = mid` instead of `low = mid + 1`.** The range may stop shrinking (lesson 8.2).
- **Sorting before every single search.** Sort once, then search many times.

## Recap

- Binary search checks the middle of a sorted range and discards the half that can't hold the target.
- The invariant: if the target is present, it lies between `low` and `high`.
- Each step leaves `mid` out, so the range always shrinks and the loop ends.
- It takes about log₂ n steps: 10 for a thousand items, 20 for a million.

**You now know how binary search works and why it's fast.** Next, lesson 8.2 fixes binary searches
that loop forever or miss the last item.
