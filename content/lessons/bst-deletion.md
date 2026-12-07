---
slug: bst-deletion
title: "Deleting from a binary search tree"
topic: search-trees
kind: task
summary: "Removing an item has three cases: a leaf is cut off, a node with one child is replaced by it, and a node with two children takes its successor's key."
goal: "Delete any key from a binary search tree, handling leaves, nodes with one child and nodes with two children, in O(height)."
requires: [binary-search-trees]
aliases: [bst-node-deletion]
tags: [trees, binary-search-tree, deletion, recursion]
related: [binary-search-trees, unbalanced-tree, tree-rotations]
---
## Why you need it

> **Key idea:** taking a node out must leave a tree that **still follows the rule**.

The café drops cookies, sells out of cake, and one day retires the latte. Each removal leaves a gap,
and the tree has to close it without breaking the search tree rule: smaller keys to the left, bigger
to the right, at every node. How you close the gap depends on how many children the removed node
had, giving three cases.

## Cases 1 and 2: no child or one child

> **Key idea:** a **leaf** is just cut off; a node with **one child** is replaced by that child.

A leaf has nothing below it, so its parent simply stops pointing at it:

![Deleting the leaf cookie](images/bst-delete-leaf.svg)

A node with one child is replaced by that child, along with the child's whole subtree. That's safe:
bagel was already in mocha's right subtree, so it's dearer than mocha, and it can take cake's place
as mocha's right child.

![Deleting cake, which has one child](images/bst-delete-one-child.svg)

## Case 3: two children

> **Key idea:** copy in the **successor**, the smallest key in the right subtree, then delete that.

Deleting the root, latte, is harder: it has two subtrees, and only one of them can hang where latte
was. Instead of moving subtrees, keep the node and replace its key. The **successor**, the next
price after 3.20, is the smallest in the right subtree: go right once, then left as far as you can.

![Finding latte's successor, muffin](images/bst-delete-two-children.svg)

muffin (3.40) is dearer than everything on the left and cheaper than everything else on the right,
so it fits in the root. Copy it there, then delete the old muffin node from the right subtree. A
successor never has a left child (otherwise that child would be smaller), so that second delete is
always case 1 or case 2.

![The tree after latte is deleted](images/bst-delete-after.svg)

The **predecessor**, the biggest key in the left subtree, works just as well. Brownie (3.00) could
have taken the root instead.

## Delete in Python

> **Key idea:** a recursive delete **returns** the new root of each subtree, and the parent stores it.

```python
# delete.py
from bst import Item


def delete(node: Item | None, price: int) -> Item | None:
    """Remove the item with this price; return the new root of this subtree."""
    if node is None:
        return None  # not found: nothing changes
    if price < node.price:
        node.left = delete(node.left, price)
    elif price > node.price:
        node.right = delete(node.right, price)
    elif node.left is None:  # no left child: the right one (or None) takes its place
        return node.right
    elif node.right is None:  # only a left child: it takes its place
        return node.left
    else:  # two children: copy in the successor, then delete it from the right
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.price, node.name = successor.price, successor.name
        node.right = delete(node.right, successor.price)
    return node
```

Returning the subtree's new root means each parent just writes `node.left = delete(...)`. It doesn't
need to know which case happened below it. A leaf is handled by the first `elif`: its right child is
`None`, so `None` is returned and the parent's link is cleared.

```python
>>> from bst import in_order
>>> from cafe_menu import build
>>> from delete import delete
>>> menu = build()
>>> for price in (180, 450, 320):  # cookie (leaf), cake (one child), latte (two children)
...     menu = delete(menu, price)
>>> menu.name, [item.name for item in in_order(menu)]
('muffin', ['tea', 'scone', 'chai', 'brownie', 'muffin', 'mocha', 'bagel'])
```

The walk to the node and then to its successor both go down a single path: O(h) in total.

## Try it

Delete is easy to get subtly wrong, so test it the way lesson 1.2 suggests: against a simple
version. Write `check_delete(trials)` that, in each trial, inserts 20 random distinct prices, deletes
10 of them at random, and asserts that `in_order()` gives exactly the sorted list of the 10 that are
left.

Check your work: `check_delete(500)` runs without an `AssertionError`. Then break `delete()` on
purpose, for example by walking left instead of right to find the successor, and watch it fail.

## Common mistakes

- **Not storing the result.** `delete(menu, 320)` alone loses the change when the root is replaced;
  write `menu = delete(menu, 320)`.
- **Taking the successor from the wrong side.** It is the smallest key on the right, not the
  biggest on the left (that's the predecessor).
- **Moving the two subtrees around in case 3.** Copying the successor's key is simpler and keeps
  the shape.
- **Forgetting the item's other fields.** Copy the name along with the price.

## Recap

- A leaf is cut off.
- A node with one child is replaced by that child and its subtree.
- A node with two children takes its successor's key, then the successor is deleted from the right.
- The successor is one step right, then left as far as possible; it never has a left child.
- A recursive delete returns each subtree's new root; it costs O(h).

**You now know how to remove any item from a search tree.** Next, lesson 13.4 shows what happens to
a tree's height when items arrive in the wrong order.
