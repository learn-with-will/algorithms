---
slug: call-stack
title: "The call stack"
topic: recursion-basics
kind: concept
summary: "Every function call gets a frame on the call stack, and each frame uses memory. Python stops recursion at a depth of 1,000 with RecursionError."
goal: "Explain frames and the call stack, read a RecursionError, and know why raising the recursion limit is rarely the fix."
requires: [recursion, stacks]
aliases: [call-stack-and-activation-frames, recursion-depth-limits-in-python]
tags: [recursion, call-stack, frames, recursionerror]
related: [recursion, recursion-and-loops, stacks]
---
## Why you need it

> **Key idea:** recursion isn't free: every call that hasn't returned yet **takes up memory**.

In lesson 7.1, `total()` called itself on each category. Each of those calls had its own `result`,
its own loop position, and a place to go back to when done. Python keeps all of that somewhere
while the call is unfinished.

Knowing where explains two things you will meet: why recursion on long inputs fails with
`RecursionError`, and why a recursive function uses memory that a loop doesn't.

## Frames

> **Key idea:** each call gets a **frame**: its own local variables and where to return to.

When a function is called, Python creates a **frame** for that call. The frame holds the call's
arguments and local variables, plus the point in the caller to continue from when the call
returns. Two calls to the same function have two separate frames, which is why each `total()` call
in lesson 7.1 had its own `result`.

This version of `total()` prints a line when each call starts and when it returns, indented by how
deep the call is. It uses the `Menu` type from `menu_total.py` in lesson 7.1:

```python
# trace_total.py
from menu_total import Menu


def total(menu: Menu, name: str, depth: int = 0) -> int:
    print("  " * depth + f"call total({name})")
    result = 0
    for key, value in menu.items():
        if isinstance(value, dict):
            result += total(value, key, depth + 1)
        else:
            result += value
    print("  " * depth + f"{name} returns {result}")
    return result


drinks: Menu = {"coffee": {"latte": 320, "mocha": 360}, "tea": {"green": 250, "chai": 290}}
total(drinks, "drinks")
```

`python trace_total.py` prints:

```text
call total(drinks)
  call total(coffee)
  coffee returns 680
  call total(tea)
  tea returns 540
drinks returns 1220
```

`total(drinks)` starts first but returns last. It has to wait for `coffee` and `tea` to finish
before it knows its own answer.

## The call stack

> **Key idea:** the frames form a **stack**: the newest call is on top, and only the top one runs.

The waiting frames pile up in last-in, first-out order, exactly like the stack in lesson 5.1. This
pile is the **call stack**. A call pushes a new frame; a return pops it, and the frame below
carries on from where it stopped.

![Three frames stacked up. At the top, total of coffee is running with result 320. Below it, total of drinks waits with result 0. At the bottom, the script itself waits.](images/call-stack-frames.svg)

The deepest the stack ever gets is the **recursion depth**. For the menu it is the nesting depth,
three or four levels. That matters for memory: a recursion d calls deep keeps d frames alive at
once, so it needs O(d) extra space, even if it does nothing else.

## RecursionError

> **Key idea:** Python stops any call stack deeper than its **recursion limit**, 1,000 by default.

Here is a reasonable-looking recursive function that adds up a list of order totals:

```python
# deep.py
def add_up(orders: list[int]) -> int:
    if not orders:
        return 0
    return orders[0] + add_up(orders[1:])


print(add_up([1] * 500))
print(add_up([1] * 5000))
```

`python deep.py` prints:

```text
500
Traceback (most recent call last):
...
RecursionError: maximum recursion depth exceeded
```

The base case is fine, and each call shrinks the list. But a list of 5,000 needs 5,000 frames at
once, and Python's default limit is 1,000. The traceback in between repeats the same line and
then says how many more times it was repeated. A long, repeating traceback that ends in
`RecursionError` means one of two things: a missing or unreachable base case, or a recursion that
goes as deep as the input is long.

```python
>>> import sys
>>> sys.getrecursionlimit()
1000
```

## Raising the limit

> **Key idea:** `sys.setrecursionlimit()` lets recursion go deeper, but it **hides** the real problem.

You can raise the limit with `sys.setrecursionlimit(10_000)`, and plain Python-to-Python calls
will then go deeper. Since Python 3.11, most of those calls don't use the C stack underneath
Python, so they mainly cost memory.

Recursion that passes through C code is different, such as `repr()` of a deeply nested object. It
does use the real C stack, which is much smaller. Python 3.14 and later notice when it runs low and
raise `RecursionError` with a "Stack overflow" message. Older versions could crash the whole
interpreter.

Either way, a recursion as deep as the input is long is the real problem. `add_up()` should be a
loop, or just `sum(orders)`. Lesson 7.3 shows how to turn recursion into a loop.

> **You might think:** the limit is there because recursion is slow.
>
> **Actually:** it's there to stop runaway recursion early, with a clear error, before it uses up
> memory or the stack.

## Common mistakes

- **Raising the limit to make an error go away.** Find out why the recursion is so deep instead.
- **Recursing once per list item.** Depth equal to input size fails on long inputs; use a loop.
- **Forgetting the memory cost.** A recursion d deep uses O(d) extra space for its frames.
- **Reading only the last line of the traceback.** The repeated line shows which call recursed.

## Recap

- Each call gets a frame holding its local variables and where to return to.
- Frames form the call stack: last in, first out; only the top frame runs.
- Recursion depth d means d frames alive at once: O(d) extra memory.
- Python stops at a depth of 1,000 by default with `RecursionError`.
- Raising the limit is rarely the fix; recursion as deep as the input should become a loop.

**You now know what happens behind every function call.** Next, lesson 7.3 turns recursion into
loops, with and without a stack of your own.
