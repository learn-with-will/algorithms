---
slug: depth-first-search
title: "Depth-first search"
topic: graph-basics
kind: task
summary: "Depth-first search follows one street as far as it goes before backing up, with recursion or a stack. Use it to find a map's connected parts and to spot cycles."
goal: "Search a graph depth first with recursion or an explicit stack, split it into connected parts, and detect a cycle in an undirected graph."
requires: [breadth-first-search, call-stack, stacks]
aliases: [depth-first-search-dfs, cycle-detection-and-connectivity]
tags: [graphs, dfs, recursion, stacks]
related: [breadth-first-search, topological-sort, union-find]
---
## Why you need it

> **Key idea:** some questions don't need distances, just **"what can I reach?"**; depth first is the simplest way to ask.

The owner wants to know which customers are cut off from the café, and whether the delivery
routes have any loops a rider could go round. Neither question cares how far away anything is.
**Depth-first search** (DFS) answers them with a few lines: go down one street, then the next, as
deep as possible, and back up only at a dead end. It's the same O(V + E) as BFS, and it is the
starting point for cycle checks and for ordering tasks (lesson 16.4).

## As deep as possible

> **Key idea:** visit a place, then **recursively** visit each neighbour you haven't seen.

![DFS from the café, in the order places are reached](images/dfs-order.svg)

From the café, DFS takes the first street to ana. From ana it goes on to ben, the first neighbour
not yet seen, then to cai, dee and eli. Only at eli, where every neighbour has been seen, does it
back up. With recursion, backing up is simply returning:

```python
# dfs.py
from delivery_map import Graph


def dfs(graph: Graph, place: str, seen: set[str]) -> list[str]:
    """Go as deep as possible from place; return the places in the order first reached."""
    seen.add(place)
    order = [place]
    for neighbour in graph[place]:
        if neighbour not in seen:
            order += dfs(graph, neighbour, seen)
    return order
```

The call stack (lesson 7.2) holds the path from the start down to the current place. On a big graph
that path can be thousands of places long, beyond Python's limit of 1000 calls. Then use your own
stack, which is the same idea as lesson 7.3's loop version of a recursive function:

```python
# dfs.py (continued)


def dfs_stack(graph: Graph, start: str) -> list[str]:
    """The same walk with an explicit stack: no recursion limit."""
    seen: set[str] = set()
    order: list[str] = []
    stack = [start]
    while stack:
        place = stack.pop()
        if place in seen:
            continue
        seen.add(place)
        order.append(place)
        stack.extend(reversed(list(graph[place])))  # so the first neighbour is popped first
    return order
```

```python
>>> from delivery_map import STREETS, build
>>> from dfs import dfs, dfs_stack
>>> city = build(STREETS)
>>> dfs(city, "cafe", set())
['cafe', 'ana', 'ben', 'cai', 'dee', 'eli']
>>> dfs_stack(city, "cafe")
['cafe', 'ana', 'ben', 'cai', 'dee', 'eli']
```

Swap the stack for a queue and mark places when they're added, and you're back to BFS. The only
difference between the two searches is which waiting place goes next: the newest (DFS) or the
oldest (BFS).

## Connected parts

> **Key idea:** start a new search from every place **no earlier search reached**; each search finds one part.

A **connected part** (or **component**) is a group of places that can all reach each other. Search
from the first place, then from the first place that search didn't reach, and so on:

```python
# parts.py
from delivery_map import Graph
from dfs import dfs


def connected_parts(graph: Graph) -> list[list[str]]:
    """Group places that can reach each other."""
    seen: set[str] = set()
    parts = []
    for place in graph:
        if place not in seen:
            parts.append(dfs(graph, place, seen))  # dfs adds everything it reaches to seen
    return parts
```

```python
>>> from delivery_map import STREETS, build
>>> from parts import connected_parts
>>> connected_parts(build(STREETS))
[['cafe', 'ana', 'ben', 'cai', 'dee', 'eli'], ['gus', 'hal']]
```

Every place and street is handled once across all the searches, so it's O(V + E) in total. Gus and
hal form their own part: the café can't deliver there without a bridge.

## Finding a cycle

> **Key idea:** reaching a place you've **already seen**, by a street other than the one you came in on, closes a cycle.

In an undirected graph, DFS finds a cycle when it meets a neighbour that's already seen, unless that
neighbour is the place it just came from (the same street, walked back):

```python
# parts.py (continued)


def has_cycle(graph: Graph) -> bool:
    """True if some round trip uses each street at most once (undirected graph)."""
    seen: set[str] = set()

    def visit(place: str, came_from: str | None) -> bool:
        seen.add(place)
        for neighbour in graph[place]:
            if neighbour not in seen:
                if visit(neighbour, place):
                    return True
            elif neighbour != came_from:  # seen already, and not the street we came in on
                return True
        return False

    return any(visit(place, None) for place in graph if place not in seen)
```

```python
>>> from delivery_map import STREETS, build
>>> from parts import has_cycle
>>> has_cycle(build(STREETS))
True
>>> has_cycle(build([("cafe", "ana", 1), ("cafe", "ben", 1), ("ben", "cai", 1)]))
False
```

The map has cycles, such as café → ana → ben → café. The second graph is a tree, so it has none.
For directed graphs the rule is different: a cycle means reaching a place that's still on the
current path. Lesson 16.4 handles that case another way.

## Try it

Write `reachable(graph, start, goal)`, which returns `True` if there's any route from `start` to
`goal`. Use `dfs_stack()`'s loop, but stop as soon as `goal` is popped rather than visiting the whole
part.

Check your work: `reachable(city, "cafe", "eli")` is `True`, `reachable(city, "cafe", "hal")` is
`False`, and `reachable(city, "gus", "gus")` is `True`.

## Common mistakes

- **Forgetting the `seen` set.** On a graph with cycles, DFS then loops forever.
- **Recursing on a long path.** Past 1000 calls Python raises `RecursionError`; use a stack.
- **Treating the street you came in on as a cycle.** In an undirected graph, skip the parent.
- **Expecting DFS to find the fewest streets.** It finds a route, not the shortest one; use BFS.

## Recap

- DFS goes as deep as possible before backing up, with recursion or an explicit stack.
- It takes O(V + E), like BFS; the two differ only in taking the newest or the oldest waiting place.
- Repeated searches from unreached places split a graph into connected parts.
- In an undirected graph, a seen neighbour that isn't the parent means a cycle.
- DFS finds whether a route exists, not the shortest one.

**You now know how to explore a graph depth first.** Next, lesson 16.4 puts catering prep steps in
an order that respects every "this first" arrow.
