---
slug: hard-problems
title: "Hard problems"
topic: hard-problems-and-practice
kind: concept
summary: "The shortest round through every delivery has n! orders to try, and no fast method is known. Learn P, NP and NP-complete simply, and what people do instead."
goal: "Explain why the travelling salesperson problem explodes, describe P, NP and NP-complete in plain words, and use exact search, heuristics or bounds sensibly."
requires: [permutations-and-pruning, growth-rates, knapsack]
aliases: []
tags: [complexity, np-complete, travelling-salesperson, heuristics]
related: [permutations-and-pruning, knapsack, project-delivery-planner]
---
## Why you need it

> **Key idea:** for some problems, **no fast algorithm is known**, and recognising them saves you from hunting for one.

Every afternoon the café's courier delivers to seven customers and comes back. Which order of stops
gives the shortest ride? It sounds like Dijkstra's kind of problem, but it isn't. This is the
**travelling salesperson problem** (TSP), and despite decades of work nobody knows an algorithm that
solves it quickly for large inputs. This lesson shows why it's hard, what "hard" means precisely,
and what to do when you meet a problem like it.

## Every order of stops

> **Key idea:** n stops have **n!** possible rounds; trying them all is exact but explodes.

The streets form a grid, so the bike distance between two points is the number of blocks east-west
plus the number north-south:

```python
# stops.py
from itertools import permutations

type Point = tuple[int, int]  # (blocks east, blocks north) of the café

STOPS: dict[str, Point] = {
    "ana": (2, 8), "ben": (1, 1), "cai": (5, 8), "dee": (7, 9),
    "eli": (5, 5), "fay": (4, 0), "gil": (2, 4),
}
CAFE: Point = (0, 0)


def blocks(a: Point, b: Point) -> int:
    """Bike distance on a street grid: blocks east-west plus blocks north-south."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def round_length(order: tuple[str, ...]) -> int:
    points = [CAFE] + [STOPS[s] for s in order] + [CAFE]
    return sum(blocks(p, q) for p, q in zip(points, points[1:]))
```

The exact method tries every order, like the seatings in lesson 22.2:

```python
# stops.py (continued)


def best_round() -> tuple[int, tuple[str, ...]]:
    """Try every order of the stops: n! rounds."""
    return min((round_length(order), order) for order in permutations(STOPS))


def nearest_round() -> tuple[int, tuple[str, ...]]:
    """Always ride to the closest stop not yet visited."""
    here, left, order = CAFE, set(STOPS), []
    while left:
        nxt = min(left, key=lambda s: (blocks(here, STOPS[s]), s))
        order.append(nxt)
        left.remove(nxt)
        here = STOPS[nxt]
    return round_length(tuple(order)), tuple(order)
```

```python
>>> from stops import best_round
>>> best_round()
(32, ('ben', 'gil', 'ana', 'cai', 'dee', 'eli', 'fay'))
```

Seven stops give 7! = 5,040 rounds, which takes a hundredth of a second. Each extra stop multiplies
the count by the new number of stops:

```python
# grow.py
import random
import time

import stops

random.seed(24)
for n in (7, 8, 9, 10):
    stops.STOPS = {f"s{i}": (random.randrange(20), random.randrange(20)) for i in range(n)}
    start = time.perf_counter()
    stops.best_round()
    print(f"{n} stops: {time.perf_counter() - start:.2f} s")
```

`python grow.py` prints:

```text
7 stops: 0.01 s
8 stops: 0.05 s
9 stops: 0.47 s
10 stops: 4.99 s
```

At that speed, 12 stops would take about 11 minutes, 15 stops about three weeks, and 20 stops about
100,000 years. A faster computer barely helps: one more stop wipes out a ten-times speed-up.

## A fast guess

> **Key idea:** a **heuristic** gives a good answer quickly, with **no promise** that it's the best.

The **nearest-neighbour** rule always rides to the closest stop not yet visited. It's greedy (lesson
19.1) and takes O(n²) time, so it's instant for thousands of stops. But greedy has no proof here:

```python
>>> from stops import nearest_round
>>> nearest_round()
(48, ('ben', 'fay', 'eli', 'cai', 'ana', 'gil', 'dee'))
```

![The best round and the nearest-first round](images/delivery-rounds.svg)

48 blocks instead of 32: it finishes at dee, in the far corner, and has a long ride home. How do you
know 32 is the best without trying every order? Here, a **lower bound** settles it: any round must
reach 7 blocks east and 9 blocks north and come back, so it's at least 2 × (7 + 9) = 32 blocks long.
When a round matches a lower bound, it's optimal.

## P, NP and NP-complete

> **Key idea:** **checking** an answer can be easy even when **finding** one seems hard.

Computer scientists sort problems by how their running time grows:

- **P** is the class of problems that some algorithm solves in **polynomial time**, O(n^k) for some
  fixed k. Sorting, shortest paths and minimum spanning trees are in P.
- **NP** is the class of yes/no problems where a proposed answer can be **checked** in polynomial
  time. "Is there a round of at most 40 blocks?" is in NP: given a round, adding up its length is
  quick. Every problem in P is also in NP.
- **NP-complete** problems are the hardest in NP: a polynomial-time algorithm for any one of them
  would give one for every problem in NP. The yes/no versions of TSP and of the 0/1 knapsack are
  NP-complete, and so are thousands of others: scheduling, timetabling, packing, graph colouring.
- **NP-hard** problems are at least as hard as every problem in NP, but needn't be yes/no
  questions. "Find the shortest round" is NP-hard: answering it would answer the yes/no version.

Whether P equals NP, whether every problem that's quick to check is also quick to solve, is
**unsolved**. It's one of the Clay Mathematics Institute's Millennium Prize Problems, with a prize
of a million US dollars. Most researchers believe P ≠ NP, so for an NP-complete problem, don't
expect to find a fast exact algorithm that works on every input. The knapsack's O(n × B) table from
lesson 20.3 doesn't contradict this: it's pseudo-polynomial, fast only while the budget B stays
small.

## What people do instead

> **Key idea:** **shrink** the problem, **guess** well, or **bound** how wrong you can be.

| Approach | Example | Trade-off |
|---|---|---|
| Exact search on small inputs | brute force, backtracking with pruning, DP over subsets | correct, but only for small n |
| Heuristics | nearest neighbour, then improve by swapping pairs of stops | fast, often good, no promise |
| Approximation algorithms | for some versions of TSP, a round at most 1.5 times the best | a proven limit on how bad it can be |
| Special structure | knapsack with a small budget; a grid with a lower bound | fast, when the structure is there |

Real delivery companies combine these: exact search on small pieces, heuristics for the rest, and
bounds to know how much room for improvement is left.

## Common mistakes

- **Assuming every problem has a fast algorithm.** Some, like TSP, probably don't.
- **Treating a heuristic's answer as optimal.** Nearest neighbour was 50% longer here.
- **Giving up on small inputs.** For 10 stops, exact search takes seconds; that's often fine.
- **Calling NP "not polynomial".** NP means a yes answer can be **checked** in polynomial time.

## Recap

- The travelling salesperson problem has n! rounds; trying them all explodes past about 12 stops.
- Heuristics such as nearest neighbour are fast but can be far from the best.
- A lower bound can prove a round is optimal without trying them all.
- P: solvable in polynomial time. NP: checkable in polynomial time. NP-complete: the hardest in NP.
- P vs NP is unsolved; for NP-complete problems, use small exact searches, heuristics or approximations.

**You now know how to recognise a hard problem and what to do about it.** Next, lesson 24.2 puts the
course together into a method for problems you've never seen.
