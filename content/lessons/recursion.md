---
slug: recursion
title: "Recursion"
topic: recursion-basics
kind: task
summary: "A recursive function solves a problem by calling itself on a smaller piece. It needs a base case that stops, and a recursive case that shrinks the problem."
goal: "Write a recursive function with a base case and a recursive case, and trust the recursive call to total a nested menu."
requires: [correctness]
aliases: [anatomy-of-a-recursive-function]
tags: [recursion, base-case, functions]
related: [call-stack, recursion-and-loops, merge-sort]
---
## Why you need it

> **Key idea:** some data has the **same shape** inside itself, and recursion follows that shape.

The café's menu has categories inside categories. Drinks hold coffee and tea; food holds scones and
a cakes section. The owner wants the total price of one of everything, to check the menu board.

A loop over the top level isn't enough: some values are prices and some are whole categories, which
may hold more categories. You don't know how deep it goes. A function that calls itself on each
category handles any depth, because each category is just a smaller menu.

## A function that calls itself

> **Key idea:** a **recursive** function calls itself on a **smaller** version of its input.

Prices are in cents, so the sums stay exact. A menu is a dict whose values are prices or more
menus:

```python
# menu_total.py
type Menu = dict[str, int | Menu]


def total(menu: Menu) -> int:
    result = 0
    for value in menu.values():
        if isinstance(value, dict):
            result += total(value)  # a category: total its contents
        else:
            result += value  # an item: just its price
    return result
```

```python
# main.py
from menu_total import Menu, total

drinks: Menu = {
    "coffee": {"latte": 320, "mocha": 360},
    "tea": {"green": 250, "chai": 290},
}
menu: Menu = {
    "drinks": drinks,
    "food": {"scone": 280, "cakes": {"brownie": 300}},
}
print(f"one of everything: {total(menu) / 100:.2f}")
print(f"drinks only: {total(drinks) / 100:.2f}")
```

`python main.py` prints:

```text
one of everything: 18.00
drinks only: 12.20
```

The `type Menu = ...` line names the shape: a dict from names to either `int` or another `Menu`.
The name can mention itself, which is exactly what nested data needs.

## Base case and recursive case

> **Key idea:** every recursive function needs a **base case** that answers without calling itself.

`total()` has two kinds of work:

- The **base case**: a plain price. The answer is the price itself; no further call.
- The **recursive case**: a category. Its total is the total of its contents, so call `total()` on
  it.

Each call works on a smaller part of the menu, so the calls must eventually reach prices and stop.
Both halves matter. Without a base case, or with a recursive case that doesn't shrink the input,
the function calls itself forever, and Python stops it with `RecursionError` (lesson 7.2).

![The menu as a tree. menu totals 18.00, made of drinks 12.20 and food 5.80. drinks holds coffee 6.80 and tea 5.40; food holds scone 2.80 and cakes 3.00. The leaves are latte, mocha, green, chai, scone and brownie with their prices.](images/menu-recursion-tree.svg)

## Trust the recursive call

> **Key idea:** when you write the recursive case, **assume** the call already works.

Don't try to follow every call in your head. Read `total(value)` as "the total of this category",
and check two things:

1. **The base case is right.** A price on its own totals to itself.
2. **The recursive case is right, if the smaller calls are.** If `total()` is right for each
   category inside, adding those totals to the plain prices gives the right total here.

If both hold, the function is right for menus of any depth. This is the same reasoning as an
induction proof in maths, and it's how you'll write the recursive sorts and tree code later in the
course. Lesson 7.2 shows what Python actually does with all those calls.

## Try it

Write `find_price(menu, name)` that returns the price of the item called `name` anywhere in the
menu, or `None` if there is no such item.

1. For each key and value in the menu: if the key is `name` and the value is a price, return it.
2. If the value is a category, call `find_price()` on it, and return the result if it isn't `None`.
3. After the loop, return `None`.

Check your work: `find_price(menu, "chai")` returns `290`, `find_price(menu, "brownie")` returns
`300`, and `find_price(menu, "pizza")` returns `None`.

## Common mistakes

- **No base case.** The function never stops and ends in `RecursionError`.
- **Not shrinking the input.** Calling `total(menu)` inside `total(menu)` repeats forever.
- **Ignoring the result.** `total(value)` on its own line computes a total and throws it away.
- **Tracing every call by hand.** Check the base case and one recursive step instead.

## Recap

- A recursive function calls itself on a smaller piece of its input.
- The base case answers directly; the recursive case shrinks the problem and calls again.
- Nested data, like menus inside menus, is a natural fit for recursion.
- Trust the recursive call: if the base case is right and each step is right, the whole is right.

**You now know how to write a recursive function.** Next, lesson 7.2 looks at what Python does
with each call, and why deep recursion stops with an error.
