---
slug: tree-rotations
title: "Tree rotations"
topic: self-balancing-trees
kind: task
summary: "A rotation lifts a child above its parent and moves one subtree across. It changes the shape but keeps the order, in O(1): the tool every balanced tree uses."
goal: "Perform left and right rotations on a binary search tree, explain why they keep the order, and straighten a zig-zag with a double rotation."
requires: [unbalanced-tree]
aliases: [tree-rotations-single-and-double]
tags: [trees, rotations, balance, binary-search-tree]
related: [avl-trees, red-black-trees, unbalanced-tree]
---
## Why you need it

> **Key idea:** a balanced tree needs a way to fix its shape **locally**, without rebuilding.

Lesson 13.4 fixed a lopsided tree by rebuilding all of it, which costs O(n) every time. A
self-balancing tree instead makes a small repair right where an insert or delete made things
uneven. That repair is a **rotation**: it changes three links, takes O(1), and leaves the keys in
sorted order.

## A right rotation

> **Key idea:** the left child **moves up**, the parent **moves down** to its right, and the middle subtree **changes sides**.

![A right rotation at mocha](images/rotate-right.svg)

Before the rotation, mocha (3.60) is on top with chai (2.90) on its left. After it, chai is on top
and mocha hangs to its right. Tea stays on chai's left and cake stays on mocha's right. The only
node that changes parent is latte (3.20). It was right of chai, so it's dearer than chai, and it was
under mocha's left side, so it's cheaper than mocha. That's exactly where it ends up: mocha's left.

```python
# rotations.py
from bst import Item


def rotate_right(node: Item) -> Item:
    """Lift node's left child into its place; return the new top of this subtree."""
    top = node.left
    assert top is not None, "rotate_right needs a left child"
    node.left = top.right  # the middle subtree changes sides
    top.right = node
    return top


def rotate_left(node: Item) -> Item:
    """Lift node's right child into its place; return the new top of this subtree."""
    top = node.right
    assert top is not None, "rotate_left needs a right child"
    node.right = top.left
    top.left = node
    return top
```

A **left rotation** is the mirror image. Each function returns the new top, and the caller stores it
where the old top was, the same pattern as `delete()` in lesson 13.3.

## The order doesn't change

> **Key idea:** a rotation keeps every key on the **correct side** of every other, so inorder is the same.

```python
>>> from bst import in_order, insert
>>> from rotations import rotate_right
>>> root = None
>>> for name, price in [("mocha", 360), ("chai", 290), ("cake", 450), ("tea", 250), ("latte", 320)]:
...     root = insert(root, price, name)
>>> [item.name for item in in_order(root)]
['tea', 'chai', 'latte', 'mocha', 'cake']
>>> root = rotate_right(root)
>>> root.name, root.right.name, root.right.left.name
('chai', 'mocha', 'latte')
>>> [item.name for item in in_order(root)]
['tea', 'chai', 'latte', 'mocha', 'cake']
```

The tree is still a valid search tree. Only the heights moved: the left side got one level shorter
and the right side one level taller. That's the point: when one side is too tall, rotating moves a
level across.

## Double rotations

> **Key idea:** a **zig-zag** needs **two** rotations: first straighten it, then rotate the top.

Insert 3.20, then 2.50, then 2.90. The tree leans left, but its bottom node is on the **right** of
its parent: a zig-zag. A right rotation at 3.20 just turns it into the mirror-image zig-zag. First
rotate left at 2.50, which turns the zig-zag into a straight line, then rotate right at the top:

![A zig-zag straightened in two rotations](images/double-rotation.svg)

```python
# rotations.py (continued)


def rotate_left_right(node: Item) -> Item:
    """Fix a zig-zag whose bottom node is right of a left child."""
    assert node.left is not None
    node.left = rotate_left(node.left)
    return rotate_right(node)
```

The middle key, 2.90, ends up on top, with the smaller key on its left and the bigger one on its
right. Every rebalancing tree is built from these two rotations and their double versions.

## Try it

Write `rotate_right_left(node)`, the mirror image of `rotate_left_right()`, for a zig-zag whose
bottom node is left of a right child. Insert 2.50, then 3.20, then 2.90 into an empty tree, and fix
it.

Check your work: after the fix, the root's price is 290, its left child's is 250 and its right
child's is 320, and the tree's height (lesson 13.4's `height()`) drops from 2 to 1.

## Common mistakes

- **Dropping the middle subtree.** Set `node.left = top.right` before overwriting `top.right`, or
  latte disappears.
- **Not storing the new top.** The parent (or your `root` variable) must point at what the rotation
  returns.
- **Using one rotation on a zig-zag.** It just flips the zig-zag; it needs two.
- **Thinking rotations sort anything.** They keep the order that's already there; they only change
  the shape.

## Recap

- A right rotation lifts the left child; a left rotation lifts the right child.
- Only three links change, so a rotation is O(1).
- The middle subtree changes sides, and inorder order stays the same.
- A rotation moves one level of height from one side to the other.
- A zig-zag needs a double rotation: straighten the lower pair, then rotate the top.

**You now know the move that every balanced tree uses.** Next, lesson 14.2 decides when to rotate,
using AVL trees.
