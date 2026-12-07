---
slug: permutations-and-pruning
title: "Permutations and pruning"
topic: backtracking-search
kind: task
summary: "List every seating order for four guests, then place eight queens on a board. Cutting off dead ends early makes the search over 10 times faster."
goal: "Generate permutations by backtracking and with itertools.permutations, and use pruning on N-Queens to cut the search, measuring the difference."
requires: [backtracking]
aliases: [generate-permutations, n-queens-placement-and-pruning]
tags: [backtracking, permutations, pruning, n-queens]
related: [backtracking, hard-problems]
---
## Why you need it

> **Key idea:** a **permutation** is an ordering; n items have **n!** of them, so searching them all needs pruning.

The café is hosting a dinner for four regulars at a long table, and the owner wants to see every
seating order. Orderings, called **permutations**, are the other big family of backtracking
problems, next to subsets. They grow even faster: 4 guests have 24 orders, 10 have over 3.6 million.
This lesson generates them, then solves a classic puzzle where **pruning**, cutting off dead ends
early, is what makes the search practical.

## Every seating order

> **Key idea:** for each seat, try **every guest not yet seated**; un-choose by freeing the guest.

The choice at each step is "who sits in the next seat?". A set `used` tracks who's already seated,
so each guest appears once. Choosing adds the guest to both the row and the set; un-choosing
removes them from both:

```python
# seating.py
def seatings(guests: list[str]) -> list[list[str]]:
    """Every order of the guests, by backtracking."""
    orders: list[list[str]] = []
    row: list[str] = []
    used: set[str] = set()

    def place() -> None:
        if len(row) == len(guests):
            orders.append(row.copy())
            return
        for guest in guests:
            if guest not in used:
                used.add(guest)  # choose
                row.append(guest)
                place()  # explore
                row.pop()  # un-choose
                used.remove(guest)

    place()
    return orders
```

```python
>>> from itertools import permutations
>>> from seating import seatings
>>> guests = ["Ana", "Ben", "Cai", "Dee"]
>>> orders = seatings(guests)
>>> len(orders)
24
>>> orders[:2]
[['Ana', 'Ben', 'Cai', 'Dee'], ['Ana', 'Ben', 'Dee', 'Cai']]
>>> orders == [list(p) for p in permutations(guests)]
True
```

`itertools.permutations` produces the same orders in the same order, faster, so use it when you
want them all. Write your own when you need to **prune**: to stop building an order as soon as it
breaks a rule.

## Eight queens

> **Key idea:** place queens **row by row**, and abandon a row the moment a queen is attacked.

The **N-Queens** puzzle: place n chess queens on an n × n board so that none attacks another. A queen
attacks along its row, its column and both diagonals. Since each row needs exactly one queen, an
answer is a list `cols` where `cols[r]` is the column of the queen in row r.

Without pruning, you'd generate every arrangement with one queen per row and column, which is every
permutation of the columns, and test each finished board:

```python
# queens.py
from itertools import permutations


def queens_brute(n: int) -> tuple[int, int]:
    """Try every arrangement with one queen per row and column; check each at the end."""
    solutions = checked = 0
    for cols in permutations(range(n)):
        checked += 1
        if all(abs(cols[r] - cols[s]) != s - r for r in range(n) for s in range(r + 1, n)):
            solutions += 1
    return solutions, checked
```

Two queens share a diagonal when their column gap equals their row gap. Backtracking checks that
**while placing**: a queen goes in row r only if no queen above attacks it, so a doomed partial board
is abandoned before any of its completions are built:

```python
# queens.py (continued)

def queens_backtrack(n: int) -> tuple[int, int]:
    """Place row by row, and give up on a row as soon as a queen is attacked."""
    cols: list[int] = []
    solutions = checked = 0

    def safe(c: int) -> bool:
        r = len(cols)
        return all(c != pc and abs(c - pc) != r - pr for pr, pc in enumerate(cols))

    def place() -> None:
        nonlocal solutions, checked
        if len(cols) == n:
            solutions += 1
            return
        for c in range(n):
            checked += 1
            if safe(c):
                cols.append(c)
                place()
                cols.pop()

    place()
    return solutions, checked
```

![The first answer to eight queens](images/eight-queens.svg)

## How much pruning saves

> **Key idea:** for ten queens, pruning tries **348,150 squares** instead of checking **3,628,800 boards**.

```python
# queens_race.py
import time

from queens import queens_backtrack, queens_brute

for solve in (queens_brute, queens_backtrack):
    start = time.perf_counter()
    solutions, checked = solve(10)
    print(f"{solve.__name__}: {solutions} answers, {checked:,} checked, {time.perf_counter() - start:.2f} s")
```

`python queens_race.py` prints:

```text
queens_brute: 724 answers, 3,628,800 checked, 1.75 s
queens_backtrack: 724 answers, 348,150 checked, 0.13 s
```

Both find all 724 answers for ten queens, and the pruned search is over 10 times faster. The gap
widens with n, because pruning removes whole subtrees: a bad queen in row 2 skips every board that
starts that way. It's still exponential, though: pruning makes hard searches feasible for bigger
inputs, not fast for all inputs.

## Try it

Ana and Ben had a falling-out and mustn't sit next to each other. Write
`seatings_apart(guests, a, b)`, a copy of `seatings` that refuses to seat a guest next to the
other one, pruning the moment it would happen, rather than filtering finished orders.

Check your work: `len(seatings_apart(["Ana", "Ben", "Cai", "Dee"], "Ana", "Ben"))` is 12.

## Common mistakes

- **Forgetting to free the guest.** Without `used.remove`, later branches think the guest is seated.
- **Checking only when the board is full.** That's the brute-force search; prune while placing.
- **Generating permutations by hand when you need them all.** `itertools.permutations` is faster.
- **Thinking pruning changes the growth class.** It cuts the work a lot, but n! still grows.

## Recap

- A permutation is an ordering; n items have n! of them.
- Backtracking builds permutations seat by seat, with a set of used items.
- `itertools.permutations` lists them all; your own search can prune.
- N-Queens places a queen row by row, abandoning any queen that's attacked.
- For ten queens, pruning checks 348,150 squares instead of 3,628,800 boards.

**You now know how to search orderings and cut dead ends.** Next, chapter 23 searches text: finding a
word in the order notes, fast.
