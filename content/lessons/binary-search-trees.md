---
slug: binary-search-trees
title: "Binary search trees"
topic: search-trees
kind: task
summary: "A binary search tree keeps smaller keys left and bigger ones right, so search and insert follow one path: O(height). An inorder walk gives sorted order."
goal: "Search and insert in a binary search tree in O(height), list its items in sorted order, and answer price-range questions."
requires: [trees, binary-search]
aliases: [binary-search-tree-property, bst-search-and-insertion]
tags: [trees, binary-search-tree, search, sorted-data]
related: [bst-deletion, unbalanced-tree, bisect-module]
---
## Why you need it

> **Key idea:** a sorted list makes **search** fast but **insert** slow; a search tree makes both fast.

The menu changes all the time, and the owner keeps asking questions like "what costs 3.90?" and
"what's between 3.00 and 4.00?". A sorted list answers them with binary search (lesson 8.1), but
adding an item shifts everything after it: O(n). A **binary search tree** keeps the items in order
with links instead of positions, so adding one only means following a path down from the root.

## The search tree rule

> **Key idea:** at every node, keys in the **left** subtree are **smaller** and keys in the **right** subtree are **bigger**.

Here is the café's menu as a binary search tree, keyed by price. Each node shows a price, with the
item's name below it:

![The menu as a binary search tree, with the path to 3.90](images/bst-search-path.svg)

The rule holds for whole subtrees, not just children: everything under chai (2.90) is cheaper than
latte (3.20) at the root, and everything under mocha is dearer. So searching works like binary
search. Looking for 3.90: bigger than 3.20, go right; bigger than 3.60, go right; smaller than
4.50, go left; found it. That's 4 nodes out of 10.

## Insert and search

> **Key idea:** both follow **one path** from the root, so both cost **O(height)**.

To insert, walk down as if searching for the new price and hang the new node where the walk falls
off the tree:

```python
# bst.py
from collections.abc import Iterator
from dataclasses import dataclass


@dataclass
class Item:
    price: int  # the key, in cents
    name: str
    left: Item | None = None
    right: Item | None = None
```

Each node is an `Item` with a price, a name and two links. Inserting walks down from the root:

```python
# bst.py (continued)


def insert(root: Item | None, price: int, name: str) -> Item:
    """Add an item and return the root. Prices must be unique."""
    new = Item(price, name)
    if root is None:
        return new
    node = root
    while True:
        if price < node.price:
            if node.left is None:
                node.left = new
                return root
            node = node.left
        else:
            if node.right is None:
                node.right = new
                return root
            node = node.right
```

```python
# bst.py (continued)


def search(root: Item | None, price: int) -> str | None:
    node = root
    while node is not None and node.price != price:
        node = node.left if price < node.price else node.right
    return node.name if node else None


def in_order(node: Item | None) -> Iterator[Item]:
    if node:
        yield from in_order(node.left)
        yield node
        yield from in_order(node.right)
```

```python
# cafe_menu.py
from bst import Item, insert

MENU = [("latte", 320), ("chai", 290), ("mocha", 360), ("tea", 250), ("scone", 280),
        ("brownie", 300), ("cake", 450), ("bagel", 390), ("cookie", 180), ("muffin", 340)]


def build() -> Item | None:
    root = None
    for name, price in MENU:
        root = insert(root, price, name)
    return root
```

```python
>>> from bst import in_order, search
>>> from cafe_menu import build
>>> menu = build()
>>> search(menu, 390), search(menu, 999)
('bagel', None)
>>> [item.name for item in in_order(menu)]
['cookie', 'tea', 'scone', 'chai', 'brownie', 'latte', 'muffin', 'mocha', 'bagel', 'cake']
```

The inorder walk from lesson 13.1 returns the items cheapest first, because it visits the cheaper
left side, then the node, then the dearer right side, at every level.

Both operations cost O(h), where h is the tree's height. A tree with n nodes that's well spread out
has a height of about log₂ n, so that's O(log n). But the shape depends on the order the items were
added, and a bad order can make h as big as n − 1. Lesson 13.4 shows that happening.

## Range questions

> **Key idea:** a range search **skips** every subtree that can't hold an answer.

"Everything from 3.00 to 4.00" is an inorder walk that doesn't bother going left when the node is
already below the range, or right when it's already above it:

```python
# bst.py (continued)


def in_range(node: Item | None, low: int, high: int) -> Iterator[Item]:
    """Items priced from low to high, cheapest first, skipping subtrees that can't match."""
    if node is None:
        return
    if low < node.price:
        yield from in_range(node.left, low, high)
    if low <= node.price <= high:
        yield node
    if node.price < high:
        yield from in_range(node.right, low, high)
```

```python
>>> from bst import in_range
>>> from cafe_menu import build
>>> [(item.name, item.price) for item in in_range(build(), 300, 400)]
[('brownie', 300), ('latte', 320), ('muffin', 340), ('mocha', 360), ('bagel', 390)]
```

It never visits tea, cookie or scone: chai is 2.90, already below the range, so everything to its
left is cheaper still. The cost is O(h + k) for k results.

Python has no search tree built in. For a menu that changes rarely, a sorted list with `bisect`
(lesson 8.3) answers the same questions. A `dict` finds exact prices in O(1) but can't answer range
questions or list items in order. Lesson 14.3 covers the third-party options.

## Try it

Write `cheapest(root)` and `dearest(root)`, which return the names of the cheapest and dearest
items. You don't need to search: think about which way to walk, and when to stop.

Check your work: on the café menu, `cheapest(build())` is `'cookie'` and `dearest(build())` is
`'cake'`. Both should return `None` for an empty tree.

## Common mistakes

- **Checking only the children.** The rule covers whole subtrees: a node in the left subtree must be
  smaller than every ancestor it sits to the left of.
- **Forgetting to return the new root.** `insert(None, …)` must return the new node, or the first
  item is lost.
- **Assuming O(log n).** That needs a well-spread tree; the true cost is O(height).
- **Duplicate keys.** This version sends them right; decide what your tree should do with them.

## Recap

- In a binary search tree, smaller keys go left and bigger ones go right, at every node.
- Search and insert follow one path from the root: O(h), which is O(log n) for a well-spread tree.
- An inorder walk lists the items in sorted order.
- A range search skips subtrees outside the range: O(h + k).
- Python has none built in; `bisect` on a sorted list or a `dict` often does the job.

**You now know how a search tree keeps the menu in order.** Next, lesson 13.3 takes items off the
menu.
