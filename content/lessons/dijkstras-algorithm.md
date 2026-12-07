---
slug: dijkstras-algorithm
title: "Dijkstra's algorithm"
topic: shortest-path-algorithms
kind: task
summary: "Dijkstra's algorithm finds the fastest route from one place to every other when streets take different times: BFS with a heap in place of the queue."
goal: "Find the cheapest path from one vertex to all others in a graph with non-negative weights using Dijkstra's algorithm with heapq, in O((V + E) log V)."
requires: [breadth-first-search, priority-queues]
aliases: [single-source-shortest-paths-problem, dijkstras-algorithm-with-min-heap]
tags: [graphs, shortest-paths, dijkstra, heaps]
related: [bellman-ford, breadth-first-search, prims-algorithm]
---
## Why you need it

> **Key idea:** with **weights** on the streets, the route with the fewest streets is often **not** the fastest.

BFS (lesson 16.2) sends the rider to ana down the direct 7-minute street. Going round by ben takes
two streets but only 5 minutes. To find the fastest route to every customer, the search must handle
places in order of **time from the café**, not number of streets. That's **Dijkstra's algorithm**
(Edsger Dijkstra, 1959): BFS with a priority queue (lesson 12.3) in place of the plain queue. This
job, the cheapest path from one start to every other vertex, is the **single-source shortest-path**
problem.

## Relaxing a street

> **Key idea:** **relaxing** a street means: if going through it is faster than the best time known so far, update the time.

Keep a best-known time for each place, starting with 0 for the café and nothing for the rest. When
the search is at a place with time t and looks at a street of m minutes to a neighbour, the
neighbour can be reached in t + m. If that beats the neighbour's best-known time, or the neighbour
has no time yet, record it, along with the place it came from. That small update is called
**relaxing** the street.

## Always finish the closest place next

> **Key idea:** the place with the **smallest** time in the heap can't be improved, so it's **finished**.

Dijkstra keeps a heap of `(time, place)` pairs. It pops the smallest time, marks that place as done,
and relaxes all its streets, pushing any improved neighbours. Why can the popped place never get a
better time? Any other route to it would have to pass through some place still in the heap, which
already takes at least as long, and no street takes less than 0 minutes. That last condition
matters, and lesson 17.2 shows what happens without it.

```python
# dijkstra.py
import heapq

from delivery_map import Graph


def dijkstra(graph: Graph, start: str) -> tuple[dict[str, int], dict[str, str | None]]:
    """Fastest minutes from start to every reachable place, and each place's parent."""
    minutes = {start: 0}
    parent: dict[str, str | None] = {start: None}
    done: set[str] = set()
    heap = [(0, start)]
    while heap:
        so_far, place = heapq.heappop(heap)
        if place in done:
            continue  # a stale entry: place was finished with a smaller time
        done.add(place)  # the smallest time in the heap can't get any smaller
        for neighbour, street in graph[place].items():
            new = so_far + street
            if neighbour not in done and (neighbour not in minutes or new < minutes[neighbour]):
                minutes[neighbour] = new  # relax: a faster way to reach neighbour
                parent[neighbour] = place
                heapq.heappush(heap, (new, neighbour))
    return minutes, parent
```

`heapq` can't lower a time that's already in the heap. Instead, an improved time is pushed as a new
entry, and the old, larger one is skipped when it's popped later. Those leftovers are **stale
entries**, and the `done` check throws them away.

## The fastest routes

> **Key idea:** the parent links form a **tree of fastest routes**, and lesson 16.2's `route()` reads it.

```python
>>> from bfs import route
>>> from delivery_map import STREETS, build
>>> from dijkstra import dijkstra
>>> minutes, parent = dijkstra(build(STREETS), "cafe")
>>> minutes
{'cafe': 0, 'ana': 5, 'ben': 2, 'cai': 7, 'dee': 8, 'eli': 11}
>>> route(parent, "eli")
['cafe', 'ben', 'ana', 'cai', 'dee', 'eli']
```

![Dijkstra's fastest routes from the café](images/dijkstra-tree.svg)

BFS's route to eli, café → ana → cai → eli, uses 3 streets but takes 7 + 2 + 5 = 14 minutes. Dijkstra's
uses 5 streets and takes 11.

## How fast it is

> **Key idea:** each street causes at most **one push**, and each push or pop costs **O(log V)**.

Every place is finished once, and its streets are relaxed once, so there are at most E pushes and
E pops, each O(log E). Since E is at most V², log E is at most 2 log V, and the total is
**O((V + E) log V)**. For a city map with a million junctions, that's seconds, not years.

If you only need the route to one customer, stop as soon as that customer is popped: their time is
final then, and the rest of the map doesn't matter.

## Try it

Write `fastest_route(graph, start, goal)`, which returns `(minutes, route)` for one goal and stops
as soon as the goal is finished. Return `None` if the goal can't be reached.

Check your work: `fastest_route(city, "cafe", "eli")` returns
`(11, ['cafe', 'ben', 'ana', 'cai', 'dee', 'eli'])`, `fastest_route(city, "cafe", "ana")` returns
`(5, ['cafe', 'ben', 'ana'])`, and `fastest_route(city, "cafe", "hal")` returns `None`.

## Common mistakes

- **Using a plain queue.** That's BFS: it counts streets, not minutes.
- **Treating a popped entry as fresh without checking.** Skip stale entries for places already
  done.
- **Pushing `(place, time)`.** The heap orders by the first field, so put the time first.
- **Using it with negative weights.** A finished place can then still improve, and the answer is
  wrong (lesson 17.2).

## Recap

- Dijkstra's algorithm finds the cheapest path from one start to every vertex.
- It pops the place with the smallest known time, finishes it, and relaxes its edges.
- A popped time is final because no edge has a negative weight.
- `heapq` plus skipping stale entries gives O((V + E) log V).
- Parent links rebuild the fastest route to any place.

**You now know how to find the fastest route on a weighted map.** Next, lesson 17.2 handles edges with
negative costs, where Dijkstra goes wrong.
