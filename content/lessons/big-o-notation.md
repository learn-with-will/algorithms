---
slug: big-o-notation
title: "Big-O notation"
topic: running-time
kind: concept
summary: "Big-O keeps only how fast a step count grows: drop the constants and the smaller terms. O is an upper bound; Ω and Θ are lower and tight bounds."
goal: "Simplify a step count to Big-O, read the formal definition in plain words, and tell O, Ω and Θ apart."
requires: [counting-steps]
aliases: [asymptotic-notation-big-o, omega-and-theta-notation]
tags: [big-o, complexity, asymptotic, notation]
related: [counting-steps, growth-rates, recurrences]
---
## Why you need it

> **Key idea:** exact step counts are **precise** but hard to compare; you want the growth.

Lesson 2.1 counted n comparisons for linear search. Real code does more than compare: it also
adds to a counter, moves to the next item, returns. Count every operation in a function that
checks the day's orders for a refund flag and you might get something like 3n + 2 steps. A
function that compares every pair of customers might come to 2n² + 3n + 1.

These formulas are hard to compare at a glance, and the constants (the 3, the 2) depend on what
you decided counts as a step. What you really want to know is the **shape**: does the work grow
like n, or like n²? **Big-O notation** is the standard way to write that shape.

## Keeping the biggest term

> **Key idea:** as n grows, the fastest-growing term **dominates** and the rest stop mattering.

Take f(n) = 3n² + 5n + 20 and look at how much of the total each term is:

```python
# terms.py
for n in [10, 100, 1_000, 10_000]:
    total = 3 * n**2 + 5 * n + 20
    share = 3 * n**2 / total
    print(f"n = {n:>6}: f(n) = {total:>11,}, the 3n² term is {share:.2%} of it")
```

`python terms.py` prints:

```text
n =     10: f(n) =         370, the 3n² term is 81.08% of it
n =    100: f(n) =      30,520, the 3n² term is 98.30% of it
n =   1000: f(n) =   3,005,020, the 3n² term is 99.83% of it
n =  10000: f(n) = 300,050,020, the 3n² term is 99.98% of it
```

Two rules follow, and they are all you need most of the time:

1. **Keep only the fastest-growing term.** 3n² + 5n + 20 becomes 3n².
2. **Drop the constant factor.** 3n² becomes n². The 3 depends on the machine and on what you
   counted as one step; the n² doesn't.

So f(n) is **O(n²)**, read "big O of n squared" or "order n squared". Linear search's 3n + 2 is
O(n). A function that does 500 steps whatever the input is O(1), "constant time".

## The definition

> **Key idea:** O(g(n)) means "from some point on, **at most** a fixed multiple of g(n)".

The rules come from a precise definition. In plain text:

> f(n) is O(g(n)) if there are two positive numbers c and n₀ such that f(n) ≤ c · g(n) for every
> n ≥ n₀.

In words: once n is big enough (at least n₀), f(n) never goes above c copies of g(n). The
constant c swallows the dropped constant factors; n₀ lets you ignore the small sizes where the
smaller terms still matter.

Example: 3n + 2 is O(n). Pick c = 4 and n₀ = 2. For every n ≥ 2, 3n + 2 ≤ 3n + n = 4n. That's it:
one choice of c and n₀ that works is enough. You can spot-check it in Python:

```python
>>> all(3 * n + 2 <= 4 * n for n in range(2, 100_000))
True
```

A spot check is not a proof (it stops at 100,000), but the one-line argument above covers every n.

## Upper, lower and tight bounds

> **Key idea:** O is "at most", Ω is "at least", and Θ is **both**.

Because O only promises "at most", it is an **upper bound**. Linear search is O(n), and it is also,
technically, O(n²) and O(2ⁿ): n comparisons are certainly at most n². True, but useless. Two more
symbols make the meaning exact:

| Symbol | Read as | Means |
|---|---|---|
| O(g(n)) | big O | grows **at most** like g(n) |
| Ω(g(n)) | big Omega | grows **at least** like g(n) |
| Θ(g(n)) | big Theta | grows **exactly** like g(n): both O and Ω |

Linear search's worst case is Θ(n): it needs n comparisons, never fewer and never more. Its best
case is Θ(1).

In everyday talk, and in most of this course, people write O and mean the tightest bound they
know, so "linear search is O(n)" means "it grows like n". When the difference matters, as in the
sorting limit of lesson 11.1, you'll see Ω and Θ.

> **You might think:** Big-O tells you how long the code takes.
>
> **Actually:** it tells you how the time **grows**. An O(n) function can be slower than an O(n²)
> one for small n if its constant is large. Big-O wins only once n is big enough, but on real data
> that point usually arrives quickly.

## Reading Big-O from code

> **Key idea:** steps in a row **add**; a loop **multiplies** by how many times it runs.

You rarely need the definition to find a Big-O. Look at the structure:

```python
# shapes.py
def first_order(orders: list[int]) -> int:
    return orders[0]                      # one step: O(1)


def total(prices: list[int]) -> int:
    result = 0
    for price in prices:                  # n passes
        result += price                   # O(1) each, so O(n)
    return result


def has_repeat(cards: list[str]) -> bool:
    for i in range(len(cards)):           # n passes
        for j in range(i + 1, len(cards)):  # up to n passes each
            if cards[i] == cards[j]:
                return True
    return False                          # O(n²) in the worst case


print(first_order([1042, 1043]), total([350, 280, 420]), has_repeat(["A7", "B2", "A7"]))
```

`python shapes.py` prints:

```text
1042 1050 True
```

Two blocks one after another cost O(n) + O(n²), which is O(n²): keep the biggest. Two inputs of
different sizes, say n orders and m menu items, keep both letters: checking every order against
every item is O(n · m), not O(n²).

## Common mistakes

- **Keeping constants.** O(2n) and O(n + 10) are both just O(n).
- **Merging different inputs.** n orders and m items give O(n + m) or O(n · m), not O(n).
- **Forgetting hidden loops.** `if x in orders` inside a loop over orders is O(n²) (lesson 2.1).
- **Calling O(1) "fast".** It means "doesn't grow with n"; a constant 10,000 steps is still O(1).

## Recap

- Big-O describes how a step count grows: keep the biggest term, drop the constant.
- f(n) is O(g(n)) if f(n) ≤ c · g(n) for all n ≥ n₀, for some positive c and n₀.
- O is an upper bound, Ω a lower bound, Θ both; everyday "O" usually means the tight bound.
- From code: steps in a row add, loops multiply, different inputs keep different letters.

**You now know how to write and read Big-O.** Next, lesson 2.3 tours the growth rates you'll meet
in this course and what they mean in practice.
