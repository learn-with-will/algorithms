---
slug: dynamic-arrays
title: "Dynamic arrays"
topic: arrays-and-lists
kind: task
summary: "A list keeps spare slots and grows by a fixed proportion when it runs out, so append is O(1) amortized: rare copies spread over many cheap appends."
goal: "Explain how a Python list grows, why append is O(1) amortized, and build lists without the shared-row trap."
requires: [arrays]
aliases: [dynamic-array-geometric-growth, amortized-analysis-fundamentals, preallocating-and-building-arrays]
tags: [dynamic-arrays, amortized, lists, append]
related: [arrays, hash-collisions, queues]
---
## Why you need it

> **Key idea:** an array has a **fixed** size, yet a list keeps accepting `append()`.

Lesson 3.1 said an array is one row of slots in memory. The row can't simply get longer: the
memory right after it may already belong to something else. Yet the kiosk appends order after
order all day, and every append is fast.

The trick is called a **dynamic array**: an array that keeps some spare slots and, when they run
out, moves everything to a bigger row. Moving everything sounds expensive, and once in a while it
is. This lesson shows why, on average, it costs almost nothing, and introduces **amortized**
analysis, the tool for "rare expensive steps among many cheap ones".

## Length and capacity

> **Key idea:** a list's **capacity** (slots reserved) is usually bigger than its length (slots used).

A dynamic array tracks two numbers:

- **length**: how many items it holds, what `len()` returns;
- **capacity**: how many slots it has reserved in memory.

While length < capacity, `append()` just writes into the next free slot: O(1). When the list is
full, `append()` has to:

1. reserve a new, bigger row of slots;
2. copy every reference from the old row into the new one: O(n);
3. release the old row, then write the new item.

## Watching a list grow

> **Key idea:** CPython grows a list in **jumps**, each a bit bigger than the last.

`sys.getsizeof()` returns how many bytes an object occupies, so it reveals the reserved capacity.
This program appends 150 items and prints the lengths at which the size jumped:

```python
# growth_jumps.py
import sys

orders: list[int] = []
size = sys.getsizeof(orders)
jumps = []
for number in range(150):
    orders.append(number)
    if sys.getsizeof(orders) != size:
        size = sys.getsizeof(orders)
        jumps.append(len(orders))
print(jumps)
```

`python growth_jumps.py` prints, on CPython 3.14 and 3.15:

```text
[1, 5, 9, 17, 25, 33, 41, 53, 65, 77, 93, 109, 129, 149]
```

The list grew only 14 times in 150 appends, and the gaps between growths get wider: 4, 4, 8, 8,
8, 8, 12, 12, 12, 16, 16, 20, 20. Each time, CPython reserves roughly an eighth more than the new
length, plus a few slots. These exact numbers are a CPython detail and can change between
versions; the idea, growing in proportion to the current size, is what matters.

## Why append is O(1) amortized

> **Key idea:** if the array grows by a **fixed proportion**, the copying averages out to a constant per append.

Textbooks usually explain it with doubling, which is easiest to count. Start with capacity 1 and
double whenever the list is full. Over n appends, the copies happen at sizes 1, 2, 4, 8, …, up to
n, and

> 1 + 2 + 4 + … + n < 2n

So n appends cause fewer than 2n copies in total: fewer than **two copies per append** on
average, however large n gets. Each append is O(1) **amortized**: averaged over the whole sequence.
Amortized is a guarantee, not luck. Unlike the average case of lesson 2.1, it assumes nothing
about the input; it is simply the total cost divided by the number of operations.

Growing by a fixed *amount* instead does not work. This simulation counts copies for both:

```python
# copies.py
def copies(n: int, grow: str) -> int:
    capacity, length, total = 1, 0, 0
    for _ in range(n):
        if length == capacity:
            total += length
            capacity = capacity * 2 if grow == "double" else capacity + 10
        length += 1
    return total


for n in [1_000, 10_000, 100_000]:
    d, a = copies(n, "double"), copies(n, "add 10")
    print(f"n = {n:>7,}: doubling {d / n:.2f} copies per append, +10 {a / n:,.1f}")
```

`python copies.py` prints:

```text
n =   1,000: doubling 1.02 copies per append, +10 49.6
n =  10,000: doubling 1.64 copies per append, +10 499.6
n = 100,000: doubling 1.31 copies per append, +10 4,999.6
```

With doubling, the cost per append stays below 2. With "+10 slots", it grows with n: n appends
cost O(n²) in total. CPython's eighth-and-a-bit is a smaller proportion than doubling, which
wastes less memory and copies a bit more often, but it is still a proportion, so append stays
O(1) amortized.

> **You might think:** O(1) amortized means every single append is fast.
>
> **Actually:** the append that triggers a resize copies the whole list: O(n). Only the average
> over many appends is O(1). That's fine for a kiosk, but it matters in code that must never pause.

## Building lists

> **Key idea:** `[0] * n` copies **references**, so `[[0] * 3] * 2` gives two names for one row.

When you know the size in advance, `[0] * n` creates the whole list at once: n slots, each
referring to the same `0`. A list comprehension such as `[0 for _ in range(n)]` or
`[price * 2 for price in prices]` also builds the list in one go. All of these are O(n).

The trap is a table of rows. Multiplying a list of lists copies the reference to the row, not the
row:

```python
>>> tables = [[0] * 3] * 2
>>> tables[0][0] = 5
>>> tables
[[5, 0, 0], [5, 0, 0]]
>>> tables = [[0] * 3 for _ in range(2)]
>>> tables[0][0] = 5
>>> tables
[[5, 0, 0], [0, 0, 0]]
```

The comprehension runs `[0] * 3` once per row, so each row is a new list. You'll build tables like
this for dynamic programming in chapter 20.

## Try it

Add a third rule to `copies.py`: grow by half (`capacity + capacity // 2 + 1`).

1. Add the rule as `grow == "half"` and print its copies per append next to the other two.
2. Before running it, predict: closer to doubling, or to "+10"?

Check your work: "half" prints 2.10, 2.42 and 2.76 copies per append for n = 1,000, 10,000 and
100,000. That is a little more than doubling, because each growth is smaller, but it never passes
3, however large n gets. Any fixed *proportion* keeps appends O(1) amortized.

## Common mistakes

- **`[[0] * n] * m` for a table.** All m rows are the same list. Use a comprehension.
- **Expecting every append to be quick.** A resize copies everything once in a while.
- **Growing a list from the front.** `insert(0, x)` shifts every item, whatever the capacity.

## Recap

- A dynamic array keeps spare capacity and moves to a bigger row when it runs out.
- CPython grows a list by about an eighth plus a few slots: a fixed proportion.
- Growing by a proportion makes `append()` O(1) amortized; growing by a fixed amount makes it O(n).
- Amortized cost is the total cost divided by the number of operations, with no assumption about the input.
- `[0] * n` copies references; build tables of rows with a comprehension.

**You now know how a list grows and why append stays cheap.** Next, lesson 3.3 uses lists for two
techniques that turn O(n²) loops into O(n).
