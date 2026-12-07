---
slug: red-black-trees
title: "Red-black trees"
topic: self-balancing-trees
kind: concept
summary: "A red-black tree colours each node and keeps four rules that hold its height under 2 log₂(n + 1). How it compares with AVL, and Python's options."
goal: "State the red-black rules and what they guarantee, compare red-black and AVL trees, and choose a sorted structure in Python."
requires: [avl-trees]
aliases: [red-black-tree-invariants, avl-vs-red-black-trees]
tags: [trees, red-black-tree, balance, sorted-data]
related: [avl-trees, bisect-module, binary-search-trees]
---
## Why you need it

> **Key idea:** red-black trees are **looser** than AVL trees, so they **rotate less** when the data changes.

An AVL tree keeps its two sides within one level everywhere, which can mean rotations at several
levels when items are deleted. A **red-black tree** allows a bit more lean in exchange for less
repair work. Its height can be up to twice the best possible, but an insert never needs more than 2
rotations and a delete never more than 3. That trade suits code that changes data as often as it
reads it, and it is why many standard libraries use red-black trees for their sorted maps.

## The four rules

> **Key idea:** every node is **red** or **black**, and the colours follow four rules.

1. Every node is red or black.
2. The root is black.
3. A red node never has a red child.
4. Every path from a node down to an empty spot passes the **same number of black nodes**.

![A red-black tree of ten prices](images/red-black-tree.svg)

Check the picture against the rules. The root, 3.20, is black. The red nodes 2.80 and 3.60 have only
black children, and the red leaves 1.80, 3.00 and 3.90 have no children. Every path from the root
to an empty spot meets exactly two black nodes: for example 3.20 then 2.50 on the way to 1.80, or
3.20 then 4.50 on the way to 3.90. The colours aren't data; they're bookkeeping that the insert and
delete code uses to decide when to recolour and when to rotate.

## What the rules guarantee

> **Key idea:** the height of a red-black tree is at most **2 log₂(n + 1)**.

The guarantee follows from rules 3 and 4 in two steps.

1. Say every path from the root passes b black nodes (rule 4). Ignore the red nodes, and the black
   ones still form a tree in which every path has b nodes, so it has at least 2ᵇ − 1 of them. So
   n ≥ 2ᵇ − 1, which means b ≤ log₂(n + 1).
2. Red nodes can't follow each other (rule 3), so a path has at most one red node per black one.
   The longest path is at most 2b, which is at most 2 log₂(n + 1).

So search, insert and delete all take O(log n). The insert and delete procedures restore the rules
with a few recolourings and at most 2 or 3 rotations. They are longer to write than AVL's four cases
and are rarely written by hand outside a textbook or a library.

## AVL or red-black?

> **Key idea:** AVL trees are **shorter**; red-black trees are **cheaper to change**.

| | AVL tree | Red-black tree |
|---|---|---|
| balance rule | sides within 1 level at every node | the four colour rules |
| height, at most | about 1.44 log₂ n | 2 log₂(n + 1) |
| rotations per insert | at most 2 (one single or double) | at most 2 |
| rotations per delete | possibly one at every level | at most 3 |
| suits | lots of lookups, few changes | frequent inserts and deletes |
| used in | fewer standard libraries | Java's `TreeMap`, the usual C++ `std::map` implementations, the Linux kernel |

Both are O(log n) for everything; the difference is a constant factor, and it only matters at large
scale. Databases and file systems use a third kind, the **B-tree**, whose nodes hold hundreds of
keys each to match the pages a disk reads at once.

## Sorted data in Python

> **Key idea:** Python has **no built-in sorted tree**; reach for a sorted list, `dict`, or a third-party package.

There's no `TreeMap` in Python's standard library. The usual choices:

- **A sorted list with `bisect`** (lesson 8.3): O(log n) searches and range questions, O(n) inserts,
  but those inserts are a single fast memory move in C. Fine up to many thousands of items.
- **A `dict`** (lesson 6.1): O(1) lookups by exact key, but no order by key and no range questions.
  Sort the keys when you need a listing.
- **`sortedcontainers`** (third-party, `pip install sortedcontainers`): `SortedList`, `SortedDict`
  and `SortedSet` with O(log n) operations. Under the hood it's not a tree but a list of sorted
  lists, which suits Python's speed profile better than millions of node objects.
- **`heapq`** (lesson 12.3), when you only ever need the smallest item.

Write your own balanced tree to learn how one works, as in this chapter, or when no library fits.

## Try it

Represent each node as `(key, red, left, right)` with `None` for an empty spot, and write
`black_height(node)`. It returns the number of black nodes on every path from the node down to an
empty spot (count the empty spot itself as 1), and raises `ValueError` if a red node has a red child
or if two paths disagree.

Check your work: build the tree in the picture; `black_height()` on its root returns 3. Recolour 2.50
red and it raises (two reds in a row); recolour only 3.00 black and it raises (paths disagree).

## Common mistakes

- **Thinking red-black trees are perfectly balanced.** One path can be twice as long as another.
- **Counting black nodes along only one path.** Rule 4 is about every path from each node.
- **Assuming fewer rotations means faster lookups.** AVL trees are shorter, so their lookups are a
  little faster.
- **Writing a balanced tree in Python by default.** A sorted list with `bisect`, a `dict` or
  `sortedcontainers` is usually simpler and faster.

## Recap

- A red-black tree colours each node red or black and keeps four rules.
- No red node has a red child, and every path down passes the same number of black nodes.
- Together the rules keep the height at most 2 log₂(n + 1): O(log n) operations.
- AVL trees are shorter; red-black trees need fewer rotations when data changes.
- Python has no built-in sorted tree: use `bisect` on a sorted list, a `dict`, or `sortedcontainers`.

**You now know the two classic balanced trees, and chapter 14 is done.** Next, chapter 15's project
puts heaps, search and sorting to work in the café's kitchen.
