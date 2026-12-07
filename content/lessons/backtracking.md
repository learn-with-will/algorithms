---
slug: backtracking
title: "Backtracking"
topic: backtracking-search
kind: task
summary: "List every combination of drink extras within 2 euros: choose, explore, un-choose. Learn the pattern, its tree, and the bug when un-choose is missing."
goal: "Write a backtracking search (choose, explore, un-choose), draw its state-space tree, fix a missing un-choose, and list subsets with itertools.combinations."
requires: [recursion, call-stack, knapsack]
aliases: [backtracking-search-state-space, state-restoration-the-unchoose-step, generate-subsets-and-combinations]
tags: [backtracking, recursion, combinations, subsets]
related: [permutations-and-pruning, recursion, knapsack]
---
## Why you need it

> **Key idea:** **backtracking** builds answers one choice at a time and **undoes** each choice to try the next.

The kiosk wants a "build your drink" screen that lists every combination of extras a customer can
add for at most 2 euros. Dynamic programming (chapter 20) finds the **best** combination, but here
the café wants **all** of them. Backtracking is the standard way to list every answer, and to stop
early on branches that can't work.

## Choose, explore, un-choose

> **Key idea:** for each extra: **choose** it, **explore** the rest, **un-choose** it; then explore **without** it.

Go through the extras in order. For each one there are two branches: take it, or skip it. A single
list, `chosen`, holds the current choices. Taking an extra appends it, the recursion explores every
way to finish, and then the extra is popped off so the list is back as it was for the "skip" branch.
That pop is the **un-choose** step, and it's what gives backtracking its name: after exploring, you
step back.

```python
# extras.py
type Extra = tuple[str, int]  # (extra, price in cents)

EXTRAS: list[Extra] = [("oat milk", 50), ("extra shot", 80), ("syrup", 60), ("cream", 70)]


def combos_within(extras: list[Extra], budget: int) -> list[list[str]]:
    """Every set of extras whose total is at most budget."""
    found: list[list[str]] = []
    chosen: list[str] = []

    def explore(i: int, left: int) -> None:
        if i == len(extras):
            found.append(chosen.copy())  # a copy: chosen keeps changing
            return
        name, price = extras[i]
        if price <= left:
            chosen.append(name)  # choose
            explore(i + 1, left - price)  # explore
            chosen.pop()  # un-choose
        explore(i + 1, left)  # skip this extra

    explore(0, budget)
    return found
```

```python
>>> from extras import EXTRAS, combos_within
>>> combos = combos_within(EXTRAS, 200)
>>> len(combos)
14
>>> combos[:3]
[['oat milk', 'extra shot', 'syrup'], ['oat milk', 'extra shot', 'cream'], ['oat milk', 'extra shot']]
>>> combos[-1]
[]
```

The last combination is "no extras", which is also a valid choice.

## The state-space tree

> **Key idea:** the calls form a tree of **partial answers**; a branch that can't work is **cut off** early.

Each call is a node: a partial answer with some extras decided. Its children are the two ways to
decide the next extra. The leaves are complete answers. This is the **state-space tree**, and
backtracking walks it depth-first, like DFS in lesson 16.3. Here is the tree for three of the
extras:

![The take-or-skip tree for three extras](images/extras-tree.svg)

The `if price <= left` test is a **pruning** check. Taking all three would cost 210 cents, so that
branch stops at once instead of carrying on. With n extras the full tree has 2^n leaves, so
backtracking is exponential in the worst case. Pruning is what keeps it practical: the earlier a
dead end is spotted, the more of the tree is skipped.

## The missing un-choose

> **Key idea:** without the pop, **old choices leak** into every later branch.

Delete the `chosen.pop()` line and run it again. The count is still 14, but the lists are nonsense:

```text
['oat milk', 'extra shot', 'syrup']
['oat milk', 'extra shot', 'syrup', 'cream']
['oat milk', 'extra shot', 'syrup', 'cream']
['oat milk', 'extra shot', 'syrup', 'cream', 'syrup', 'cream']
```

Every branch shares the same `chosen` list, so each "skip" branch still holds the extras the "take"
branch appended. The rule: **every change made before exploring is undone after exploring**. The
other half of the same bug is appending `chosen` itself instead of `chosen.copy()`: every entry in
`found` would be the same list object, which ends up empty.

## Subsets with itertools

> **Key idea:** to list **every** subset, `itertools.combinations` does the work; backtracking wins when you can **prune**.

`itertools.combinations(items, k)` gives every way to pick k items, in order, without repeats.
Looping k from 0 to n gives all 2^n subsets:

```python
>>> from itertools import combinations
>>> from extras import EXTRAS
>>> subsets = [c for k in range(len(EXTRAS) + 1) for c in combinations(EXTRAS, k)]
>>> len(subsets)
16
>>> len([c for c in subsets if sum(price for _, price in c) <= 200])
14
```

For four extras, both are instant. The difference is that `combinations` builds every subset and
filters afterwards, while backtracking never builds the ones that are already over budget. With
thirty extras, that's the difference between a billion subsets and only the ones that fit.

## Try it

Some customers want to spend an exact amount of loyalty credit. Write `combos_exact(extras, total)`,
which lists the sets of extras costing exactly `total`. Prune when the money left goes below zero,
and record an answer as soon as it reaches exactly zero.

Check your work: `combos_exact(EXTRAS, 130)` gives `[['oat milk', 'extra shot'], ['syrup', 'cream']]`.

## Common mistakes

- **Forgetting to un-choose.** Every append before the recursive call needs a pop after it.
- **Storing the shared list instead of a copy.** All stored answers end up as the same object.
- **Pruning too late.** Check a partial answer as soon as it can fail, not only at the leaves.
- **Expecting it to be fast in general.** Backtracking is exponential; pruning helps, but it can't
  change the worst case.

## Recap

- Backtracking builds an answer choice by choice: choose, explore, un-choose.
- The calls form a state-space tree, walked depth-first.
- Pruning cuts off branches that can't lead to an answer.
- A missing un-choose leaks old choices into later branches.
- `itertools.combinations` lists subsets; backtracking can skip the hopeless ones.

**You now know the backtracking pattern.** Next, lesson 22.2 orders guests around a table and places
eight queens, cutting off dead ends as early as possible.
