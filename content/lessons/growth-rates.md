---
slug: growth-rates
title: "Growth rates"
topic: running-time
kind: concept
summary: "The growth rates you'll meet most, from O(1) to O(n!), what they mean for a million orders, and how Big-O also measures memory."
goal: "Name the common growth rates, estimate how large an input each can handle, and describe an algorithm's extra memory with Big-O."
requires: [big-o-notation]
aliases: [common-complexity-classes, space-complexity-and-auxiliary-memory]
tags: [growth-rates, logarithms, complexity, memory]
related: [big-o-notation, binary-search, hard-problems]
---
## Why you need it

> **Key idea:** the growth rate decides whether a job takes a **blink** or a **lifetime**.

The café wants a nightly report over every order ever placed: about a million of them. You have
three ideas for one part of the report. One is O(n log n), one is O(n²), one tries every
combination and is O(2ⁿ). Which ones will finish before the café opens?

Big-O (lesson 2.2) gives each idea a label. This lesson turns the labels into numbers you can feel,
so that "O(n²)" immediately means "fine for a thousand orders, hopeless for a million".

## Logarithms in one minute

> **Key idea:** log₂ n is **how many times you can halve** n before you reach 1.

Halve 8 and you get 4, then 2, then 1: three halvings, so log₂ 8 = 3. Halve 1,000 about ten times
and you reach 1, so log₂ 1,000 ≈ 10. A million needs only about 20 halvings.

That is why logarithmic algorithms are so cheap: each step throws away half of what's left.
Binary search (lesson 8.1) does exactly that. In Big-O the base of the logarithm doesn't matter:
log₂ n and log₁₀ n differ only by a constant factor, which Big-O drops, so books just write
O(log n).

## The common growth rates

> **Key idea:** a handful of growth rates cover almost **every** algorithm in this course.

| Growth | Name | Café example |
|---|---|---|
| O(1) | constant | look up a price by name in a dict |
| O(log n) | logarithmic | binary search in a sorted price list |
| O(n) | linear | add up one receipt |
| O(n log n) | "n log n" | sort the day's orders |
| O(n²) | quadratic | compare every pair of customers |
| O(2ⁿ) | exponential | try every combination of extras |
| O(n!) | factorial | try every order of delivery stops |

The list is in order: each row grows faster than the one above it. The first four are usually
fine even for millions of items. Quadratic is fine for thousands. The last two are only usable
for very small n, and chapter 24 is about what to do when a problem seems to need them.

## Side by side

> **Key idea:** the gap between the rows becomes **astronomical** as n grows.

This program prints each growth rate for n = 10, 1,000 and 1,000,000. For 2ⁿ and n! the numbers
get too long to print, so it prints how many digits they have instead:

```python
# growth.py
import math


def digits(log10_value: float) -> str:
    if log10_value < 13:
        return f"{10**log10_value:,.0f}"
    return f"{math.floor(log10_value) + 1:,} digits"


for n in [10, 1_000, 1_000_000]:
    print(f"n = {n:,}")
    print(f"  log2 n    {math.log2(n):,.0f}")
    print(f"  n log2 n  {n * math.log2(n):,.0f}")
    print(f"  n²        {n**2:,}")
    print(f"  2ⁿ        {digits(n * math.log10(2))}")
    print(f"  n!        {digits(math.lgamma(n + 1) / math.log(10))}")
```

`math.lgamma(n + 1)` is the natural logarithm of n!, so dividing by ln 10 gives log₁₀ of n!
without ever building the huge number. `python growth.py` prints:

```text
n = 10
  log2 n    3
  n log2 n  33
  n²        100
  2ⁿ        1,024
  n!        3,628,800
n = 1,000
  log2 n    10
  n log2 n  9,966
  n²        1,000,000
  2ⁿ        302 digits
  n!        2,568 digits
n = 1,000,000
  log2 n    20
  n log2 n  19,931,569
  n²        1,000,000,000,000
  2ⁿ        301,030 digits
  n!        5,565,709 digits
```

For a million orders, an O(n log n) report does about 20 million steps; an O(n²) one does a
million million. The exponential idea needs a number of steps with 301,030 digits.

## How big can n get

> **Key idea:** turn the growth rate into a **size limit** for a time budget.

On the computer used to write this course, a simple Python loop (`for i in range(n): s += i`) ran
about 30 million passes per second. Real algorithms do more work per step, so treat these as
optimistic limits for roughly one second of work:

| Growth | Largest n in about a second |
|---|---|
| O(log n) | any n you can store |
| O(n) | about 30 million |
| O(n log n) | about 1.5 million |
| O(n²) | about 5,000 |
| O(2ⁿ) | about 24 |
| O(n!) | about 10 |

So before writing code, look at the size of your input and the growth rate of your idea. A
million orders rules out anything quadratic; twenty delivery stops rules out trying every order.

> **You might think:** a faster computer fixes a slow algorithm.
>
> **Actually:** a computer 100 times faster lets an O(n²) algorithm handle only 10 times more
> data, because 10² = 100. An O(2ⁿ) one gets about 7 more items, because 2⁷ ≈ 100.
> A better growth rate beats better hardware.

## Memory

> **Key idea:** Big-O measures **memory** the same way it measures steps.

An algorithm uses memory as well as time. **Space complexity** describes how the *extra* memory
grows with n, not counting the input itself:

- `cheapest()` from lesson 1.2 keeps one variable, whatever the list size: O(1) extra space.
- `sorted(prices)` builds a new list as long as the old one: O(n) extra space.
- `prices.sort()` reorders the list itself instead of building a copy. An algorithm that works
  inside its input like this is called **in place**.
- A function that calls itself uses memory for every call that hasn't finished yet (lesson 7.2).

Time and memory often trade against each other. Checking whether any loyalty card appears twice
takes O(n²) time and O(1) extra space with two loops. Remembering the cards already seen in a set
takes O(n) time and O(n) extra space instead (lesson 6.1).

## Common mistakes

- **Judging by small tests.** At n = 10, 2ⁿ is only 1,024. Always ask what happens at the real size.
- **Ignoring memory.** An O(n) algorithm that copies a list of a hundred million items may run out
  of memory before time becomes a problem.
- **Treating the time limits as exact.** They are orders of magnitude for simple steps, useful for
  ruling ideas out, not for promising a deadline.

## Recap

- log₂ n counts halvings: about 10 for a thousand, 20 for a million.
- From slowest-growing to fastest: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), O(n!).
- In about a second, Python handles millions of items at O(n log n) but only thousands at O(n²).
- Space complexity describes extra memory; in-place algorithms need little or none.
- A better growth rate beats faster hardware.

**You now know the growth rates and what they cost.** Next, chapter 3 looks at Python's list, the
structure behind most of these examples, starting with lesson 3.1.
