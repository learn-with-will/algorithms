---
slug: project-delivery-planner
title: "Project: the delivery planner"
topic: hard-problems-and-practice
kind: build
summary: "Build the café's delivery planner: prep order by topological sort, the bag by knapsack, travel times by Dijkstra, and the round by exact search, all tested."
goal: "Combine topological sort, a 0/1 knapsack, Dijkstra and exact route search in one program, and test each part against a slower method on random inputs."
requires: [bellman-ford, topological-sort, knapsack, hard-problems]
aliases: []
tags: [project, graphs, dijkstra, knapsack, topological-sort, testing]
related: [project-kitchen-queue, hard-problems, solving-new-problems]
---
## What you'll build

> **Key idea:** a real task is **several** problems in a row; each one matches a technique from Track 3.

Every afternoon the café sends a courier out with deliveries. Before the bike leaves, four questions
need answers, and you've already met the tool for each:

| Question | Tool | Cost |
|---|---|---|
| In what order should the parcels be prepared? | topological sort (lesson 16.4) | O(V + E) |
| Which parcels fit in the 4 kg bag for the most value? | 0/1 knapsack (lesson 20.3) | O(n × capacity) |
| How long is the ride between any two stops? | Dijkstra from each stop (lesson 17.1) | O(k (V + E) log V) |
| In what order should the stops be visited? | exact search over every order (lesson 24.1) | O(k! × k) |

You'll write six files: `bag.py`, `city.py`, `times.py`, `route.py`, `planner.py` and
`test_planner.py`. They reuse `delivery_map.py` from lesson 16.1, `dijkstra.py` from 17.1,
`bellman_ford.py` from 17.2 and `prep.py` from 16.4, so keep those in the same folder. As in the
kitchen project, every fast part is tested against a slower method that's obviously right. You need
Python 3.14 or later; nothing to install.

## Steps

**Step 1. The bag.** In `bag.py`, a parcel is a tuple of customer, grams and order total in euros.
Write `pack_bag(parcels, capacity)`, the 0/1 knapsack from lesson 20.3 with grams as the cost and
euros as the value. Then walk back through the table to return the chosen parcels, in their
original order.

**Step 2. The city.** In `city.py`, list the streets between the café and seven customers, with
minutes on each, and build the graph with `build()` from `delivery_map.py`. Add today's seven
parcels.

**Step 3. Travel times.** In `times.py`, write `time_table(graph, places)`, which runs Dijkstra from
each place and returns a dict from `(a, b)` to minutes. If some place can't be reached, raise a
`ValueError` naming both places.

**Step 4. The round.** In `route.py`, write `round_minutes(table, stops)` for a round that starts
and ends at the café, `best_round(table, stops)` that tries every order, and
`nearest_round(table, stops)` that always rides to the closest stop not yet visited. Both return the
minutes and the order.

**Step 5. The plan.** In `planner.py`, print the prep order with `prep_order` from lesson 16.4,
choose the bag, build the time table for the café and the chosen stops, and print both rounds.

**Step 6. Tests.** In `test_planner.py`, check each part on 200 random cases: the time table against
Bellman–Ford (lesson 17.2), the bag against trying every subset, and the rounds against each other:
the exact round must be a real round and never longer than the nearest-first guess.

## Check your work

- `python planner.py` packs ben, cai, dee and fay: 4,000 g, worth 59 euros.
- The best round takes 37 minutes; nearest first takes 48, because it rides from ben to dee.
- `python test_planner.py` reports that 3 tests passed on 200 random cases each.
- With all seven parcels on a cargo bike, `best_round` tries 5,040 orders and finds 49 minutes;
  nearest first takes 64.
- On lesson 16.1's map, `time_table(build(STREETS), ["cafe", "gus"])` raises
  `ValueError: no route from cafe to gus`.

## Solution

```python
# bag.py
type Parcel = tuple[str, int, int]  # (customer, grams, order total in euros)


def pack_bag(parcels: list[Parcel], capacity: int) -> list[Parcel]:
    """0/1 knapsack: the parcels worth the most that fit in the bag."""
    n = len(parcels)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, (_, grams, euros) in enumerate(parcels, start=1):
        for c in range(capacity + 1):
            table[i][c] = table[i - 1][c]
            if grams <= c:
                table[i][c] = max(table[i][c], table[i - 1][c - grams] + euros)
    chosen: list[Parcel] = []
    c = capacity
    for i in range(n, 0, -1):  # walk back: did parcel i change the best value?
        if table[i][c] != table[i - 1][c]:
            chosen.append(parcels[i - 1])
            c -= parcels[i - 1][1]
    return chosen[::-1]
```

The table has 8 × 4,001 cells here, about 32,000: fine. Weighing in grams makes the table wide; if
weights were in milligrams, it would be a thousand times wider. That's the pseudo-polynomial cost
from lesson 20.3.

```python
# city.py
from bag import Parcel
from delivery_map import Graph, build

STREETS = [
    ("cafe", "ana", 8), ("cafe", "ben", 6), ("cafe", "gil", 5), ("ana", "ben", 3),
    ("ana", "cai", 7), ("ben", "dee", 8), ("cai", "dee", 7), ("cai", "eli", 8),
    ("dee", "fay", 6), ("eli", "fay", 7), ("fay", "gil", 3), ("gil", "ben", 9),
]
CITY: Graph = build(STREETS)

PARCELS: list[Parcel] = [
    ("ana", 1200, 18), ("ben", 800, 9), ("cai", 1500, 24), ("dee", 600, 11),
    ("eli", 900, 14), ("fay", 1100, 15), ("gil", 1400, 12),
]
```

```python
# times.py
from delivery_map import Graph
from dijkstra import dijkstra

type Table = dict[tuple[str, str], int]  # (from, to) -> fastest minutes


def time_table(graph: Graph, places: list[str]) -> Table:
    """Fastest minutes between every pair of places: one Dijkstra run per place."""
    table: Table = {}
    for a in places:
        minutes, _ = dijkstra(graph, a)
        for b in places:
            if b not in minutes:
                raise ValueError(f"no route from {a} to {b}")
            table[a, b] = minutes[b]
    return table
```

The fastest ride between two stops may pass other customers' doors. The table hides that: the round
only cares about minutes from stop to stop.

```python
# route.py
from itertools import permutations

from times import Table


def round_minutes(table: Table, stops: list[str], home: str = "cafe") -> int:
    """Minutes to ride from home through the stops in order and back home."""
    path = [home, *stops, home]
    return sum(table[a, b] for a, b in zip(path, path[1:]))


def best_round(table: Table, stops: list[str], home: str = "cafe") -> tuple[int, list[str]]:
    """Exact: try all n! orders of the stops."""
    return min((round_minutes(table, list(order), home), list(order)) for order in permutations(stops))
```

```python
# route.py (continued)


def nearest_round(table: Table, stops: list[str], home: str = "cafe") -> tuple[int, list[str]]:
    """Fast guess: always ride to the closest stop not yet visited."""
    here, left, order = home, set(stops), []
    while left:
        here = min(left, key=lambda s: (table[here, s], s))
        order.append(here)
        left.remove(here)
    return round_minutes(table, order, home), order
```

```python
# planner.py
from bag import pack_bag
from city import CITY, PARCELS
from prep import Steps, prep_order
from route import best_round, nearest_round
from times import time_table

PREP: Steps = {
    "brew coffee": [], "print labels": [], "fill flasks": ["brew coffee"],
    "pack parcels": ["print labels", "fill flasks"], "load bag": ["pack parcels"],
}
BAG_GRAMS = 4000

print("Prep:", ", ".join(prep_order(PREP)))
chosen = pack_bag(PARCELS, BAG_GRAMS)
stops = [customer for customer, _, _ in chosen]
grams, euros = sum(p[1] for p in chosen), sum(p[2] for p in chosen)
print(f"Bag: {', '.join(stops)} ({grams} g, {euros} euros)")
table = time_table(CITY, ["cafe", *stops])
for name, plan in (("Best round", best_round), ("Nearest first", nearest_round)):
    minutes, order = plan(table, stops)
    print(f"{name}: cafe -> {' -> '.join(order)} -> cafe, {minutes} min")
```

`python planner.py` prints:

```text
Prep: brew coffee, print labels, fill flasks, pack parcels, load bag
Bag: ben, cai, dee, fay (4000 g, 59 euros)
Best round: cafe -> ben -> cai -> dee -> fay -> cafe, 37 min
Nearest first: cafe -> ben -> dee -> fay -> cai -> cafe, 48 min
```

![The planner's city and today's best round](images/planner-city.svg)

Nearest first rides from ben to dee because dee is closest, then on to fay, and is left with cai,
far from both fay and the café. The exact round fetches cai early and finishes past gil, near home.

```python
# test_planner.py
import random
from itertools import combinations

from bag import Parcel, pack_bag
from bellman_ford import bellman_ford
from delivery_map import build
from route import best_round, nearest_round, round_minutes
from times import time_table


def random_city(rng: random.Random, n: int) -> list[tuple[str, str, int]]:
    """A connected city: a chain through every place, plus a few extra streets."""
    places = [f"p{i}" for i in range(n)]
    streets = [(places[i], places[i + 1], rng.randint(1, 9)) for i in range(n - 1)]
    linked = {frozenset((a, b)) for a, b, _ in streets}
    for _ in range(n):
        a, b = rng.sample(places, 2)
        if frozenset((a, b)) not in linked:  # build() keeps only one street per pair
            linked.add(frozenset((a, b)))
            streets.append((a, b, rng.randint(1, 9)))
    return streets
```

The `linked` check came from a failing test. The first version allowed two streets between the same
pair of places. Bellman–Ford, which reads every edge, used the faster one, while `build()` keeps
only the last one it sees, so the two methods disagreed. Random tests find surprises like this.

```python
# test_planner.py (continued)


def test_time_table(rng: random.Random) -> None:
    """Dijkstra's table must match Bellman-Ford, a slower method from lesson 17.2."""
    streets = random_city(rng, rng.randint(2, 8))
    places = sorted({p for a, b, _ in streets for p in (a, b)})
    edges = [(a, b, w) for a, b, w in streets] + [(b, a, w) for a, b, w in streets]
    table = time_table(build(streets), places)
    for a in places:
        slow = bellman_ford(places, edges, a)
        assert all(table[a, b] == slow[b] for b in places)


def test_pack_bag(rng: random.Random) -> None:
    """The DP bag must be worth as much as the best of every possible subset."""
    parcels: list[Parcel] = [(f"c{i}", rng.randint(1, 20), rng.randint(1, 30)) for i in range(rng.randint(0, 8))]
    capacity = rng.randint(0, 40)
    chosen = pack_bag(parcels, capacity)
    assert sum(p[1] for p in chosen) <= capacity
    best = max(sum(p[2] for p in subset) for k in range(len(parcels) + 1)
               for subset in combinations(parcels, k) if sum(p[1] for p in subset) <= capacity)
    assert sum(p[2] for p in chosen) == best
```

```python
# test_planner.py (continued)


def test_rounds(rng: random.Random) -> None:
    """The exact round is a real round, and never longer than the nearest-first guess."""
    streets = random_city(rng, rng.randint(2, 7))
    places = sorted({p for a, b, _ in streets for p in (a, b)})
    home, stops = places[0], places[1:]
    table = time_table(build(streets), places)
    best, order = best_round(table, stops, home)
    guess, guess_order = nearest_round(table, stops, home)
    assert sorted(order) == sorted(guess_order) == stops
    assert round_minutes(table, order, home) == best <= guess


for test in (test_time_table, test_pack_bag, test_rounds):
    rng = random.Random(24)
    for _ in range(200):
        test(rng)
print("3 tests passed on 200 random cases each")
```

`python test_planner.py` prints:

```text
3 tests passed on 200 random cases each
```

The round test can't compare `best_round` with a slower exact method, because trying every order
**is** the slow method. Instead it checks what must be true of any correct answer: every stop
appears once, the reported minutes match the order, and it's never longer than nearest first.

## Recap

- A real task splits into smaller problems, each with a matching technique.
- Topological sort orders the prep; a 0/1 knapsack fills the bag; Dijkstra builds the travel times.
- Exact search over every order finds the best round for a handful of stops; nearest first is a
  fast guess that cost 11 extra minutes today.
- Each fast part is tested against a slower method, or against properties every answer must have.
- A failing random test exposed a hidden assumption in `build()`: one street per pair of places.

**You now know how to combine the techniques of this course in one program, and the course is
done.** Next, practise the method from lesson 24.2 on new problems in the Coding Problems course,
and come back to any lesson whenever a problem reminds you of it.
