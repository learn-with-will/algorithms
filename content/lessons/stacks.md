---
slug: stacks
title: "Stacks"
topic: stacks-queues
kind: task
summary: "A stack hands back the last item you put on it first. A Python list is a fine stack: append and pop at the end are O(1). Undo and bracket checks use one."
goal: "Use a Python list as a stack to build an undo button and check that brackets are balanced."
requires: [dynamic-arrays]
aliases: [lifo-stack-operations, balanced-brackets-with-stacks]
tags: [stacks, lifo, undo, brackets]
related: [queues, monotonic-stacks, call-stack]
---
## Why you need it

> **Key idea:** some jobs always need the **most recent** item first.

A customer at the café's kiosk adds a latte, a muffin and a flat white, then removes the muffin.
Pressing **Undo** should bring the muffin back. Pressing it again should take the flat white
away. Undo always reverses the newest action that is still in place.

A structure that hands back the newest item first is a **stack**. It is one of the simplest
structures in this course, and it turns up everywhere: undo buttons, bracket checking, the way
Python runs function calls (lesson 7.2) and depth-first search (lesson 16.3).

## Last in, first out

> **Key idea:** a stack is **LIFO**: last in, first out.

Think of a pile of trays. You put a tray on top (**push**) and take the top one off (**pop**). You
never reach into the middle. A stack has just these operations:

| Operation | Meaning | Python list | Cost |
|---|---|---|---|
| push | put an item on top | `stack.append(x)` | O(1) amortized |
| pop | take the top item off | `stack.pop()` | O(1) |
| peek | look at the top item | `stack[-1]` | O(1) |
| is empty | any items left? | `not stack` | O(1) |

A Python list is a good stack because the top is its **end**, where adding and removing are cheap
(lesson 3.2). Never use the front of the list as the top: `insert(0, x)` and `pop(0)` shift every
item.

## An undo button

> **Key idea:** record every action on a **history** stack; undo pops and reverses the newest one.

The kiosk keeps the basket in one list and the history in another, used as a stack. Each entry
remembers what happened and where, so undo can put things back exactly:

```python
# kiosk.py
class Kiosk:
    def __init__(self) -> None:
        self.basket: list[str] = []
        self.history: list[tuple[str, str, int]] = []  # a stack

    def add(self, item: str) -> None:
        self.basket.append(item)
        self.history.append(("add", item, len(self.basket) - 1))

    def remove(self, item: str) -> None:
        index = self.basket.index(item)
        del self.basket[index]
        self.history.append(("remove", item, index))

    def undo(self) -> None:
        if not self.history:
            return
        action, item, index = self.history.pop()
        if action == "add":
            del self.basket[index]
        else:
            self.basket.insert(index, item)
```

```python
# main.py
from kiosk import Kiosk

kiosk = Kiosk()
for item in ["latte", "muffin", "flat white"]:
    kiosk.add(item)
kiosk.remove("muffin")
print(kiosk.basket)
kiosk.undo()
print(kiosk.basket)
kiosk.undo()
print(kiosk.basket)
```

`python main.py` prints:

```text
['latte', 'flat white']
['latte', 'muffin', 'flat white']
['latte', 'muffin']
```

The first undo reverses the removal and puts the muffin back at position 1. The second undo
reverses the last remaining action, adding the flat white. Because undo always works from the top,
every older action finds the basket exactly as it left it.

## Checking brackets

> **Key idea:** each closing bracket must match the **most recent** opening bracket still open.

The café writes promo rules such as `(latte and (before 10 or member))`. Before saving a rule, the
kiosk checks that its brackets are balanced. Brackets nest, so a closing bracket always belongs to
the newest unclosed opening one. That is a stack:

```python
# brackets.py
PAIRS = {")": "(", "]": "[", "}": "{"}


def balanced(text: str) -> bool:
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack
```

```python
>>> from brackets import balanced
>>> balanced("(latte and (before 10 or member))")
True
>>> balanced("(latte and (before 10 or member)")
False
>>> balanced("latte) and (member")
False
>>> balanced("[size in (small, medium])")
False
```

A rule can fail in three ways, and the stack spots each one:

| Problem | Example | What the stack shows |
|---|---|---|
| a closer with nothing open | `latte) and (member` | the stack is empty at `)` |
| the wrong kind of closer | `[size in (small, medium])` | `]` pops a `(` |
| an opener never closed | `(latte and (before 10 or member)` | one `(` left at the end |

Each character is pushed or popped at most once, so the check is O(n) for a rule of n characters.

More practice:
[LeetCode #20: Valid Parentheses](https://learn-with-will.github.io/coding-problems/lesson/valid-parentheses)
is this exact check, and
[LeetCode #32: Longest Valid Parentheses](https://learn-with-will.github.io/coding-problems/lesson/longest-valid-parentheses)
pushes it further.

## Try it

Add a **Redo** button to `Kiosk`.

1. Keep a second stack, `redo_stack`. When `undo()` reverses an action, push that action onto it.
2. Write `redo()`: pop from `redo_stack` and do the action again, recording it in `history`.
3. Any new `add()` or `remove()` must clear `redo_stack`, because the old future no longer applies.

Check your work: add a latte and a muffin, undo, then redo: the basket is `['latte', 'muffin']`.
Add a latte, undo, add a scone, then redo: nothing happens, and the basket is `['scone']`.

## Common mistakes

- **Using the front of a list as the top.** `insert(0, x)` and `pop(0)` are O(n); use the end.
- **Popping an empty stack.** `[].pop()` raises `IndexError`; check `if not stack` first.
- **Forgetting the leftovers.** A bracket check must also fail if openers remain at the end.
- **Undo that only remembers the item.** Store enough (here the index) to reverse the action exactly.

## Recap

- A stack is last in, first out: push on top, pop from the top.
- A Python list is a good stack: `append()`, `pop()` and `stack[-1]` are all O(1).
- An undo button is a history stack; redo is a second stack.
- Balanced brackets: push openers, and every closer must match the opener on top.

**You now know how and when to use a stack.** Next, lesson 5.2 does the opposite: first in, first
out.
