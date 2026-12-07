---
slug: queues
title: "Queues"
topic: stacks-queues
kind: task
summary: "A queue serves items in the order they arrived. In Python use collections.deque: popleft() is O(1), while list.pop(0) shifts every item and is O(n)."
goal: "Model waiting orders as a queue with collections.deque, and measure why list.pop(0) is the wrong tool."
requires: [stacks, doubly-linked-lists]
aliases: [fifo-queue-operations, collections-deque-vs-list-pop0]
tags: [queues, fifo, deque]
related: [stacks, priority-queues, breadth-first-search]
---
## Why you need it

> **Key idea:** waiting orders must be served in the order they **arrived**.

Orders reach the barista one after another. Order 1041 came first, so it should be made first,
then 1042, then 1043. Serving the newest order first, like a stack, would leave the first customer
waiting forever at busy times.

A structure that serves items in arrival order is a **queue**. Queues show up wherever work waits
its turn: print jobs, messages between programs, and breadth-first search (lesson 16.2).

## First in, first out

> **Key idea:** a queue is **FIFO**: first in, first out.

New items join at the **back** of the queue (**enqueue**) and leave from the **front**
(**dequeue**). Both ends are busy, which is exactly what a Python list is bad at: its front is
expensive to change.

| Operation | Meaning | `deque` | `list` |
|---|---|---|---|
| enqueue | join at the back | `q.append(x)`: O(1) | `orders.append(x)`: O(1) amortized |
| dequeue | leave from the front | `q.popleft()`: O(1) | `orders.pop(0)`: O(n) |
| peek | look at the front | `q[0]`: O(1) | `orders[0]`: O(1) |
| size | how many wait | `len(q)`: O(1) | `len(orders)`: O(1) |

`collections.deque` (say "deck", short for double-ended queue) is built for this. Lesson 4.2
showed what it is inside: a doubly linked list of blocks, so both ends are O(1).

## Orders waiting for the barista

> **Key idea:** `append()` at the back, `popleft()` from the **front**.

```python
# barista.py
from collections import deque

waiting: deque[int] = deque()
for order in [1041, 1042, 1043]:
    waiting.append(order)
print("waiting:", list(waiting))

first = waiting.popleft()
print("making", first)
waiting.append(1044)
print("waiting:", list(waiting), "next up:", waiting[0])
```

`python barista.py` prints:

```text
waiting: [1041, 1042, 1043]
making 1041
waiting: [1042, 1043, 1044] next up: 1042
```

A `deque` can also keep only the newest items. The screen over the counter shows the last three
orders called. `deque(maxlen=3)` drops an item from the other end whenever a fourth arrives:

```python
>>> from collections import deque
>>> called = deque(maxlen=3)
>>> for order in [1041, 1042, 1043, 1044]:
...     called.append(order)
>>> list(called)
[1042, 1043, 1044]
```

## Why not list.pop(0)

> **Key idea:** `pop(0)` **shifts** every remaining item, so emptying a list this way is O(n²).

It is tempting to use a list and `pop(0)`. On a quiet day nobody notices. With a long queue, every
`pop(0)` moves all the remaining references one slot left. This script serves 100,000 orders both
ways:

```python
# serve_all.py
import time
from collections import deque

N = 100_000

orders = list(range(N))
start = time.perf_counter()
while orders:
    orders.pop(0)
print(f"list.pop(0):     {time.perf_counter() - start:.3f} s")

waiting = deque(range(N))
start = time.perf_counter()
while waiting:
    waiting.popleft()
print(f"deque.popleft(): {time.perf_counter() - start:.3f} s")
```

`python serve_all.py` prints something like this (timings vary by machine):

```text
list.pop(0):     1.135 s
deque.popleft(): 0.004 s
```

The list does about n²/2 shifts in total, around 5 billion for 100,000 orders. CPython moves them
with fast memory copies, but it still loses by a factor of about 250. Double N and the list takes
more than four times as long; the deque takes twice as long.

> **You might think:** `queue.Queue` is the queue to use.
>
> **Actually:** `queue.Queue` is for passing work between threads, and it adds locking you don't
> need otherwise. In a single thread, use `deque`.

## Try it

Write `serve(waiting, n)` that takes up to `n` orders from the front of a deque and returns them as
a list, oldest first. It must not fail when fewer than `n` orders are waiting.

Check your work: with `deque([1041, 1042, 1043])`, `serve(waiting, 2)` returns `[1041, 1042]` and
leaves `deque([1043])`. A second call `serve(waiting, 5)` returns `[1043]` and leaves the deque
empty.

## Common mistakes

- **Using `list.pop(0)` as a queue.** Each call is O(n); use `deque.popleft()`.
- **Popping the wrong end.** `deque.pop()` takes the newest item, which makes it a stack.
- **Indexing deep into a deque.** `q[0]` and `q[-1]` are O(1), but `q[i]` in the middle is slower.
- **Reaching for `queue.Queue` without threads.** It's for threads; `deque` is simpler and faster.

## Recap

- A queue is first in, first out: join at the back, leave from the front.
- `collections.deque` gives O(1) `append()` and `popleft()`.
- `list.pop(0)` shifts every item: serving 100,000 orders was about 250 times slower.
- `deque(maxlen=k)` keeps only the newest k items.
- `queue.Queue` is for threads; use `deque` otherwise.

**You now know how to queue work in Python.** Next, lesson 5.3 keeps a stack in sorted order to
answer "how long until a better day?" in one pass.
