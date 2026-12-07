---
slug: topological-sort
title: "Topological sort"
topic: graph-basics
kind: task
summary: "Prep steps with \"this first\" rules form a directed graph. A topological sort lists every step after the ones it needs; a cycle means no order exists."
goal: "Order tasks so that every prerequisite comes first with Kahn's algorithm, detect when a cycle makes that impossible, and use graphlib.TopologicalSorter."
requires: [depth-first-search, queues]
aliases: []
tags: [graphs, topological-sort, directed-graphs, scheduling]
related: [depth-first-search, breadth-first-search, project-delivery-planner]
---
## Why you need it

> **Key idea:** when tasks depend on each other, you need an order where **every task comes after the ones it needs**.

A catering order has prep steps, and some must happen before others: grind the beans before brewing,
bake the scones before slicing them, slice and whip the cream before filling. With seven steps you
can work it out by hand; with seventy, or with a build system compiling a thousand files, you need
an algorithm. Putting the steps of a directed graph in such an order is a **topological sort**.

## Steps as a directed graph

> **Key idea:** draw an **arrow** from each step to the steps that need it; a valid order never goes against an arrow.

![The catering prep steps as a directed graph](images/catering-steps.svg)

Each step is a vertex, and an arrow from a to b means "a must be done before b". The green steps
have no arrows coming in: they wait for nothing. In code, it's easiest to write down what each step
needs, which is also the format Python's `graphlib` uses:

```python
# prep.py
from collections import deque

type Steps = dict[str, list[str]]  # step -> the steps that must be done before it
```

A topological order exists only if the graph has no cycle. If "brew" needed "pack" and "pack" needed
"brew", neither could ever start. A directed graph with no cycles is called a **DAG** (directed
acyclic graph).

## Kahn's algorithm

> **Key idea:** repeatedly do a step that's **waiting on nothing**, then tick it off the steps it unlocks.

Count how many unfinished steps each step is waiting on. Any step waiting on 0 can be done now, so
put it in a queue. Each time you do a step, every step it unlocks waits on one fewer, and any that
reach 0 join the queue:

```python
# prep.py (continued)


def prep_order(steps: Steps) -> list[str]:
    """Kahn's algorithm: repeatedly do a step whose prerequisites are all done."""
    waiting_on = {step: len(before) for step, before in steps.items()}
    unlocks: dict[str, list[str]] = {step: [] for step in steps}
    for step, before in steps.items():
        for earlier in before:
            unlocks[earlier].append(step)
    ready = deque(step for step, count in waiting_on.items() if count == 0)
    order = []
    while ready:
        step = ready.popleft()
        order.append(step)
        for later in unlocks[step]:
            waiting_on[later] -= 1
            if waiting_on[later] == 0:
                ready.append(later)
    if len(order) < len(steps):
        raise ValueError("the steps form a cycle: no valid order")
    return order
```

```python
# catering.py
from prep import Steps, prep_order

catering: Steps = {
    "grind beans": [],
    "brew coffee": ["grind beans"],
    "bake scones": [],
    "slice scones": ["bake scones"],
    "whip cream": [],
    "fill scones": ["slice scones", "whip cream"],
    "pack order": ["brew coffee", "fill scones"],
}
for number, step in enumerate(prep_order(catering), start=1):
    print(number, step)
```

`python catering.py` prints:

```text
1 grind beans
2 bake scones
3 whip cream
4 brew coffee
5 slice scones
6 fill scones
7 pack order
```

Each step and each arrow is handled once: **O(V + E)**. Other valid orders exist too, such as
whipping the cream first. A topological order is usually not unique.

## When there's a cycle

> **Key idea:** if the queue empties while steps are **still waiting**, those steps are stuck in a cycle.

Steps in a cycle each wait on another step in the cycle, so none ever reaches 0. Kahn's algorithm
notices because it finishes with fewer steps than it started with:

```python
>>> from prep import prep_order
>>> prep_order({"brew": ["pack"], "pack": ["brew"], "grind": []})
Traceback (most recent call last):
  ...
ValueError: the steps form a cycle: no valid order
```

So a topological sort doubles as a cycle check for directed graphs. DFS can also produce a
topological order: list each step when its recursive visit **finishes**, then reverse that list.
Kahn's version is easier to follow, and it shows which steps are ready at each moment.

## graphlib

> **Key idea:** Python's **`graphlib.TopologicalSorter`** does this for you, in the same input format.

```python
>>> from graphlib import CycleError, TopologicalSorter
>>> steps = {"brew coffee": ["grind beans"], "pack order": ["brew coffee"], "grind beans": []}
>>> list(TopologicalSorter(steps).static_order())
['grind beans', 'brew coffee', 'pack order']
>>> try:
...     list(TopologicalSorter({"brew": ["pack"], "pack": ["brew"]}).static_order())
... except CycleError as error:
...     print(error.args)
('nodes are in a cycle', ['brew', 'pack', 'brew'])
```

`CycleError` even names the cycle. `TopologicalSorter` can also hand out steps as they become ready,
with `get_ready()` and `done()`, which suits several workers running steps in parallel.

## Try it

Two cooks can work at once, so the owner wants the steps in **rounds**: everything that can start
now, then everything those unlock, and so on. Write `rounds(steps)` by changing Kahn's algorithm to
take the whole `ready` group at a time.

Check your work: `rounds(catering)` returns `[['grind beans', 'bake scones', 'whip cream'],
['brew coffee', 'slice scones'], ['fill scones'], ['pack order']]`: four rounds, so the order needs at
least four time slots however many cooks there are.

## Common mistakes

- **Drawing arrows the wrong way.** Decide once whether an arrow means "before" or "needs", and
  stick to it.
- **Forgetting the cycle check.** Without it, a cycle silently drops the stuck steps from the order.
- **Leaving out steps that need nothing.** Every step must be a key, even with an empty list.
- **Expecting one right answer.** Many orders can be valid; test the rule, not one exact list.

## Recap

- Tasks with "this first" rules form a directed graph; a valid order never goes against an arrow.
- Kahn's algorithm repeatedly takes a task waiting on nothing and updates what it unlocks: O(V + E).
- A topological order exists only for a graph with no cycles, a DAG.
- If tasks are left over at the end, they're stuck in a cycle.
- `graphlib.TopologicalSorter` does the same job and names the cycle in a `CycleError`.

**You now know how to order dependent tasks, and chapter 16 is done.** Next, lesson 17.1 finds the
fastest route, minutes and all, with Dijkstra's algorithm.
