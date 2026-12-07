---
slug: huffman-coding
title: "Huffman coding"
topic: greedy
kind: task
summary: "Give common characters short codes and rare ones long codes. Build a Huffman tree with a heap, read prefix-free codes off it, and shrink the order log."
goal: "Build a Huffman tree greedily with a heap, read prefix-free codes from it, encode and measure the saving against 8 bits per character."
requires: [interval-scheduling, priority-queues, trees]
aliases: [huffman-coding-compression]
tags: [greedy, compression, heaps, trees]
related: [greedy-algorithms, priority-queues, trees]
---
## Why you need it

> **Key idea:** if some characters are **much more common** than others, giving them **shorter codes** saves space.

The till logs every order as one letter: L for latte, T for tea, C for cake, S for scone, M for
muffin. Stored as text, each letter takes 8 bits. But lattes are half of all orders, and muffins are
rare. **Huffman coding** (David Huffman, 1952) gives each character a code of 0s and 1s whose length
depends on how often it appears, and it builds those codes with a greedy algorithm and a heap.

## Prefix-free codes

> **Key idea:** if **no code is the start of another**, a stream of bits decodes without separators.

Variable-length codes cause a problem: if L were `0` and T were `01`, the bits `01` could be T or L
followed by something else. Codes where no code is the beginning of another are called
**prefix-free** (or prefix codes). With them, you read bits until they match a code, output that
character, and start again. There's never a choice.

A binary tree (lesson 13.1) gives prefix-free codes. Put each character at a leaf, and let the path
from the root be its code: 0 for each step left, 1 for each step right. A leaf has no children, so
no character's path continues into another's.

## Building the tree

> **Key idea:** repeatedly **merge the two rarest** trees into one, until a single tree is left.

Huffman's greedy rule: start with one tiny tree per character, weighted by its count. Take the two
trees with the **smallest** counts, join them under a new node whose count is their sum, and put it
back. Rare characters get merged early, so they end up deep in the tree, with long codes. A heap
(lesson 12.3) hands over the two smallest each time:

```python
# huffman.py
import heapq
from collections import Counter

type Tree = str | tuple[Tree, Tree]


def build_tree(text: str) -> Tree:
    """Merge the two rarest trees until one is left."""
    counts = Counter(text)
    heap: list[tuple[int, int, Tree]] = [(n, i, char) for i, (char, n) in enumerate(counts.items())]
    heapq.heapify(heap)
    order = len(heap)  # tie-breaker, so tuples never compare two trees
    while len(heap) > 1:
        count_a, _, a = heapq.heappop(heap)
        count_b, _, b = heapq.heappop(heap)
        heapq.heappush(heap, (count_a + count_b, order, (a, b)))
        order += 1
    return heap[0][2]
```

A leaf is just the character; an inner node is a pair (left, right). Walking the tree gives the codes:

```python
# huffman.py (continued)


def codes(tree: Tree, prefix: str = "") -> dict[str, str]:
    """Left adds a 0, right adds a 1; each leaf's path is its code."""
    if isinstance(tree, str):
        return {tree: prefix or "0"}  # "or": a one-letter text still needs a code
    left, right = tree
    return codes(left, prefix + "0") | codes(right, prefix + "1")
```

## Shrinking the order log

> **Key idea:** the more **lopsided** the counts, the bigger the saving.

Here's a log of 20 orders: L appears 10 times, T 5, C 3, S and M once each.

```python
>>> from huffman import build_tree, codes
>>> log = "LLTLCLTSLLMTLCLTLLTC"
>>> tree = build_tree(log)
>>> table = codes(tree)
>>> table
{'L': '0', 'T': '10', 'S': '1100', 'M': '1101', 'C': '111'}
>>> bits = "".join(table[char] for char in log)
>>> len(bits), 8 * len(log)
(37, 160)
```

![The Huffman tree for the order log](images/huffman-tree.svg)

The log shrinks from 160 bits to 37. Even a fixed code of 3 bits per letter, enough for 5 letters,
would need 60. To decode, the reader also needs the tree, so for a tiny log like this one the saving
is smaller than it looks. For a log of a million orders, the tree is a rounding error.

Huffman's tree is the best possible prefix code when each character is coded on its own: no other
prefix-free code gives a shorter total for these counts. The proof is an exchange argument again: in
some best tree, the two rarest characters are siblings at the deepest level, so merging them first
is safe. With k distinct characters, the heap does about 2k pops and k pushes, so building the tree
is **O(k log k)**, plus O(n) to count an n-character text.

## Try it

Write `decode(tree, bits)`, which walks the tree: go left on `0`, right on `1`, and when you reach a
leaf, output its character and jump back to the root.

Check your work: `decode(build_tree(log), "0101110")` returns `'LTCL'`.

## Common mistakes

- **Using codes that aren't prefix-free.** Decoding becomes ambiguous.
- **Pushing bare trees onto the heap.** Two equal counts make Python compare the trees themselves,
  which fails for a str and a tuple; the tie-breaker number avoids that.
- **Merging the two most common trees.** It must be the two **rarest**, so they end up deepest.
- **Forgetting the tree.** The decoder needs the same tree, or the counts to rebuild it.

## Recap

- Huffman coding gives frequent characters short codes and rare ones long codes.
- Codes read from root-to-leaf paths are prefix-free, so bits decode without separators.
- The greedy step merges the two rarest trees, using a heap.
- The order log shrinks from 160 bits to 37.
- It's the best prefix code for characters coded one at a time; building it is O(k log k).

**You now know how a greedy algorithm builds an optimal code.** Next, lesson 19.4 shows the till
handing out too many coins, and why greedy breaks there.
