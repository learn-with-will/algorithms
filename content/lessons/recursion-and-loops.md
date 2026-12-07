---
slug: recursion-and-loops
title: "Recursion and loops"
topic: recursion-basics
kind: task
summary: "Python doesn't optimize tail calls, so deep recursion fails. Turn a tail call into a loop, or keep your own stack, and keep recursion where depth stays small."
goal: "Turn tail recursion into a loop, total a nested menu with an explicit stack, and decide when recursion is still the clearer choice."
requires: [call-stack]
aliases: [tail-recursion-and-iteration]
tags: [recursion, loops, explicit-stack, tail-calls]
related: [call-stack, depth-first-search, merge-sort]
---
## Why you need it

> **Key idea:** a recursion as deep as the **input is long** fails on big inputs.

Lesson 7.2 ended with `add_up()` failing on 5,000 orders. Some languages can run certain recursive
functions without growing the stack. Python can't, so you need to know how to turn recursion into a
loop, and when it's worth it.

## No tail-call optimization

> **Key idea:** in Python, even a **tail call** gets a new frame.

A **tail call** is a call that is the very last thing a function does, with nothing left to
compute after it returns. Lesson 1.1's tray calculator found the greatest common divisor with
Euclid's algorithm, and it can be written with a tail call:

```python
# gcd.py
def gcd_recursive(a: int, b: int) -> int:
    if b == 0:
        return a
    return gcd_recursive(b, a % b)  # tail call: nothing left to do after it


def gcd_loop(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a
```

Some languages notice a tail call and reuse the current frame, which turns the recursion into a
loop for free. This is called **tail-call optimization**. Python deliberately doesn't do it, partly
so that tracebacks show every call. So in Python, tail recursion still uses one frame per call.

The good news is that a tail-recursive function converts to a loop mechanically. The arguments of
the tail call become new values for the variables, and the base case becomes the loop's exit:

```python
>>> from gcd import gcd_loop, gcd_recursive
>>> gcd_recursive(84, 60), gcd_loop(84, 60)
(12, 12)
```

Euclid's algorithm needs few steps, so `gcd_recursive()` is fine in practice. `add_up()` from
lesson 7.2 is not: it recurses once per order.

## Keeping your own stack

> **Key idea:** when a function calls itself more than once, put the pending work on an **explicit stack**.

`total()` from lesson 7.1 isn't a tail call: it may call itself several times in one loop and
adds up the results. To make it a loop, keep the categories still to visit on your own stack, a
plain list:

```python
# stack_total.py
from menu_total import Menu


def total_with_stack(menu: Menu) -> int:
    result = 0
    to_visit: list[Menu] = [menu]
    while to_visit:
        current = to_visit.pop()
        for value in current.values():
            if isinstance(value, dict):
                to_visit.append(value)  # visit this category later
            else:
                result += value
    return result
```

This is the call stack from lesson 7.2 made visible. Instead of Python pushing a frame for each
category, the loop pushes the category itself. The list can grow as large as memory allows; there
is no limit of 1,000.

To see the difference, build a menu nested 5,000 levels deep:

```python
# deep_menu.py
from menu_total import Menu, total
from stack_total import total_with_stack

deep: Menu = {"latte": 320}
for level in range(5000):
    deep = {f"level {level}": deep}

print("with a stack:", total_with_stack(deep))
try:
    total(deep)
except RecursionError:
    print("recursive version: RecursionError")
```

`python deep_menu.py` prints:

```text
with a stack: 320
recursive version: RecursionError
```

## When recursion is still clearer

> **Key idea:** recursion is fine when the depth stays **small**, whatever the input size.

Converting everything to loops would be a mistake. Ask how deep the recursion gets:

| Recursion | Depth | Use |
|---|---|---|
| once per item of a list (`add_up()`) | n | a loop |
| into a real menu or folder tree | its nesting, usually under 20 | recursion is fine |
| splitting the input in half (merge sort, chapter 9) | about log₂ n, 20 for a million items | recursion is fine |
| down a balanced tree (chapter 14) | about log₂ n | recursion is fine |

Recursion often matches the shape of the problem, so it is shorter and easier to check, using the
"trust the call" reasoning from lesson 7.1. Use it when the depth is small, and switch to a loop or
an explicit stack when the depth could grow with the input.

## Try it

Rewrite `find_price(menu, name)` from lesson 7.1's Try it with an explicit stack instead of
recursion.

1. Start with `to_visit = [menu]`.
2. Pop a category, and check each of its items: return the price if the name matches, and push any
   category you find.
3. When the stack is empty, return `None`.

Check your work: it returns `290` for `"chai"` and `None` for `"pizza"` on the menu from lesson
7.1, and `320` for `"latte"` on the 5,000-level `deep` menu, where the recursive version fails.

## Common mistakes

- **Expecting Python to optimize tail calls.** It doesn't; deep tail recursion still fails.
- **Raising the recursion limit instead of converting.** It moves the failure, it doesn't remove it.
- **Using an explicit stack where recursion is clearer.** If the depth is small, keep the recursion.
- **Popping from the front of a list.** `pop(0)` is O(n); pop from the end, as a stack does.

## Recap

- A tail call is a function's last action; Python still gives it a new frame.
- Tail recursion converts mechanically to a loop.
- Other recursion converts to a loop with an explicit stack, which has no depth limit.
- Keep recursion when the depth stays small, such as nested data or halving the input.

**You now know when to recurse and when to loop.** Next, lesson 7.4 puts chapters 1 to 7 together
in a small project: the order counter.
