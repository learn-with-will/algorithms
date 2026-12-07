---
slug: graphs
title: "Graphs"
topic: graph-basics
kind: task
summary: "A graph is places joined by connections: the café's delivery map. Store it as an adjacency list (a dict of dicts) or a matrix, and know what each costs."
goal: "Describe a problem as a graph with vertices and directed or weighted edges, and store it as an adjacency list or an adjacency matrix, choosing by cost."
requires: [hash-tables, trees]
aliases: [adjacency-matrix-vs-adjacency-list]
tags: [graphs, adjacency-list, adjacency-matrix, modelling]
related: [breadth-first-search, depth-first-search, dijkstras-algorithm]
---
## Why you need it

> **Key idea:** many problems are about **things and the connections between them**; that's a graph.

The café now delivers. Customers live at places joined by streets, and each street takes some
minutes to cycle. Questions like "how do I reach Eli?", "who can't we reach at all?" and "what's the
fastest route?" are all questions about a **graph**. So are prep steps that must happen in order,
cables between branches, and friendships in a social network. Track 3 starts by learning to store
one; the following lessons search it.

## Vertices and edges

> **Key idea:** a graph has **vertices** (the places) and **edges** (the connections between pairs of them).

![The delivery map as a graph](images/delivery-map.svg)

| Word | Meaning | On the map |
|---|---|---|
| **vertex** (or node) | a thing | the café, ana, ben, … |
| **edge** | a connection between two vertices | the street from cai to dee |
| **neighbour** | a vertex joined to this one by an edge | ana's neighbours: café, ben, cai, dee |
| **weight** | a number on an edge | 1 minute from cai to dee |
| **path** | a sequence of edges, end to end | café → ben → ana |
| **cycle** | a path that returns to its start | café → ana → ben → café |

The streets go both ways, so this is an **undirected** graph. In a **directed** graph each edge
has a direction, like a one-way street or "grind the beans before brewing" (lesson 16.4). A
**weighted** graph puts a number on every edge, such as minutes, metres or euros. A tree (lesson
13.1) is a graph that's connected and has no cycles.

## An adjacency list

> **Key idea:** for each vertex, store its **neighbours**; in Python, a **dict of dicts**.

The usual way to store a graph is an **adjacency list**: each vertex maps to its neighbours. With
a dict from each place to a dict of `{neighbour: minutes}`, everything a search needs is one lookup
away:

```python
# delivery_map.py
type Graph = dict[str, dict[str, int]]  # place -> {neighbour: minutes}

STREETS = [
    ("cafe", "ana", 7), ("cafe", "ben", 2), ("ben", "ana", 3), ("ben", "cai", 8),
    ("ana", "cai", 2), ("ana", "dee", 6), ("cai", "dee", 1), ("cai", "eli", 5),
    ("dee", "eli", 3), ("gus", "hal", 4),  # gus and hal live across the river
]


def build(streets: list[tuple[str, str, int]]) -> Graph:
    """An adjacency list: each street is added in both directions."""
    graph: Graph = {}
    for a, b, minutes in streets:
        graph.setdefault(a, {})[b] = minutes
        graph.setdefault(b, {})[a] = minutes
    return graph
```

```python
>>> from delivery_map import STREETS, build
>>> city = build(STREETS)
>>> city["ana"]
{'cafe': 7, 'ben': 3, 'cai': 2, 'dee': 6}
>>> "eli" in city["cai"], city["cai"]["eli"]
(True, 5)
>>> len(city), sum(len(streets) for streets in city.values()) // 2
(8, 10)
```

There are 8 vertices and 10 edges. Each street is stored twice, once at each end, which is what makes
"who are ana's neighbours?" a single lookup. For a directed graph, store each edge only at its start.
For an unweighted one, a dict of lists or sets does the job.

## An adjacency matrix

> **Key idea:** a **V × V grid**: row a, column b holds the edge from a to b, or 0 for none.

An **adjacency matrix** numbers the vertices 0 to V − 1 and keeps a V × V grid, a list of lists. The
cell `matrix[a][b]` holds the weight of the edge from a to b, or 0 if there isn't one. Checking a
single edge is O(1), but it costs V² cells however few edges there are, and finding a vertex's
neighbours means scanning its whole row:

```python
# memory.py
import random
import tracemalloc

PLACES, STREETS = 2_000, 6_000
random.seed(16)
pairs = [random.sample(range(PLACES), 2) for _ in range(STREETS)]

tracemalloc.start()
adjacency: dict[int, dict[int, int]] = {}
for a, b in pairs:
    adjacency.setdefault(a, {})[b] = 5
    adjacency.setdefault(b, {})[a] = 5
print(f"list:   {tracemalloc.get_traced_memory()[0] / 1e6:5.1f} MB")
tracemalloc.stop()

tracemalloc.start()
matrix = [[0] * PLACES for _ in range(PLACES)]
for a, b in pairs:
    matrix[a][b] = matrix[b][a] = 5
print(f"matrix: {tracemalloc.get_traced_memory()[0] / 1e6:5.1f} MB")
```

`python memory.py` prints something like:

```text
list:     0.7 MB
matrix:  32.1 MB
```

`tracemalloc` measures the memory Python allocates between `start()` and the reading. A street map,
like most real graphs, is **sparse**: each place touches a handful of streets, not all 2,000 other
places. The matrix spends 4,000,000 cells on 6,000 streets.

| | Adjacency list | Adjacency matrix |
|---|---|---|
| memory | O(V + E) | O(V²) |
| is there an edge a–b? | O(1) with a dict of dicts | O(1) |
| list a vertex's neighbours | O(its number of neighbours) | O(V) |
| suits | sparse graphs: maps, networks | **dense** graphs, where most pairs are connected |

Searches visit every neighbour of every vertex, so with a list they cost O(V + E) in total, and with
a matrix O(V²). Use an adjacency list unless the graph is dense.

## Try it

Write `degrees(graph)`, which returns a dict from each place to its number of streets (its
**degree**), and `matrix_of(graph)`, which returns the place names in sorted order along with the
adjacency matrix in that order.

Check your work: `degrees(city)["ana"]` is 4 and `degrees(city)["gus"]` is 1. In `matrix_of(city)`,
the names start `['ana', 'ben', 'cafe', ...]`, and the first row is `[0, 3, 7, 2, 6, 0, 0, 0]`.

## Common mistakes

- **Adding an undirected edge only once.** Then b can reach a but a can't reach b.
- **Storing a directed edge both ways.** "Grind before brew" doesn't mean "brew before grind".
- **Using a matrix for a big, sparse graph.** It wastes memory and makes searches O(V²).
- **Forgetting vertices with no edges.** A place with no streets must still be a key, with an empty
  dict.

## Recap

- A graph has vertices joined by edges, which can be directed and can carry weights.
- An adjacency list maps each vertex to its neighbours; in Python, a dict of dicts.
- It uses O(V + E) memory and lists neighbours fast, so searches cost O(V + E).
- An adjacency matrix is a V × V grid: O(V²) memory, O(1) edge checks, suited to dense graphs.
- Most real graphs are sparse, so the adjacency list is the usual choice.

**You now know how to store a graph.** Next, lesson 16.2 finds the fewest streets from the café to
every customer.
