---
slug: trees
title: "Trees"
topic: search-trees
kind: concept
summary: "A tree is data where each item has children: the nested menu, a heap, a search tree. Learn its words and the four ways to walk through one."
goal: "Use the words root, parent, child, leaf, depth and height, and walk a tree in preorder, inorder, postorder and level order."
requires: [recursion, queues, binary-heaps]
aliases: [tree-traversal-orders]
tags: [trees, traversal, recursion, binary-trees]
related: [binary-search-trees, recursion, breadth-first-search]
---
## Why you need it

> **Key idea:** you've met trees **twice** already: the nested menu and the heap.

The menu in lesson 7.1 has categories inside categories. The heap in lesson 12.1 has parents and
children. Both are **trees**, and so are folders on a disk, the parts of a web page, and the search
trees in the rest of this chapter. Trees come with their own words and a few standard ways to visit
every item. Once you know them, each new tree is mostly familiar.

## Tree words

> **Key idea:** one **root** at the top; every other node has exactly one **parent**.

![A binary tree with its root, children and leaves labelled](images/tree-words.svg)

| Word | Meaning | In the picture |
|---|---|---|
| **node** | one item in the tree | each box |
| **root** | the one node with no parent | mocha |
| **child**, **parent** | a node directly below another, and the one above it | chai is a child of mocha |
| **leaf** | a node with no children | brownie, latte, tea |
| **subtree** | a node with everything below it | chai, brownie and latte |
| **depth** | the number of steps from the root down to a node | tea has depth 2 |
| **height** | the depth of the deepest node | 2 |

In a **binary tree** each node has at most two children, a **left** and a **right**. Heaps and
search trees are binary trees. The menu isn't: a category can hold any number of items.

## A binary tree in Python

> **Key idea:** a node holds its value and **links** to its left and right children, or `None`.

A heap lives in a list because it's always complete. Most trees aren't, so each node keeps links to
its children, like the linked list nodes in lesson 4.1:

```python
# tree.py
from collections.abc import Iterator
from dataclasses import dataclass


@dataclass
class Node:
    name: str
    left: Node | None = None
    right: Node | None = None
```

`Node` can mention itself in its own fields because Python 3.14 evaluates annotations only when
they're needed. On older versions, write `"Node | None"` in quotes.

## Three depth-first walks

> **Key idea:** **pre**order visits a node before its children, **post**order after, **in**order between them.

A **traversal** visits every node once. The recursive ones go deep before they go wide, and they
differ only in when the node itself is visited:

```python
# tree.py (continued)


def preorder(node: Node | None) -> Iterator[str]:
    if node:
        yield node.name
        yield from preorder(node.left)
        yield from preorder(node.right)


def inorder(node: Node | None) -> Iterator[str]:
    if node:
        yield from inorder(node.left)
        yield node.name
        yield from inorder(node.right)


def postorder(node: Node | None) -> Iterator[str]:
    if node:
        yield from postorder(node.left)
        yield from postorder(node.right)
        yield node.name
```

```python
# walks.py
from tree import Node, inorder, postorder, preorder

menu = Node("mocha",
            Node("chai", Node("brownie"), Node("latte")),
            Node("scone", None, Node("tea")))
print("preorder: ", *preorder(menu))
print("inorder:  ", *inorder(menu))
print("postorder:", *postorder(menu))
```

`python walks.py` prints:

```text
preorder:  mocha chai brownie latte scone tea
inorder:   brownie chai latte mocha scone tea
postorder: brownie latte chai tea scone mocha
```

Each one suits a different job:

- **Preorder** sees a parent before its contents: printing an outline, copying a tree.
- **Postorder** sees the contents before the parent: totals, sizes, deleting. Lesson 7.1's
  `total()` is a postorder walk; it adds up a category's items before it can return the category's
  total.
- **Inorder** visits the left side, the node, then the right side. Here it comes out alphabetical,
  and that's no accident: this tree is a search tree, the subject of lesson 13.2.

## Level order

> **Key idea:** **level order** visits the tree row by row, using a **queue**.

To visit the root, then everything at depth 1, then depth 2, use a queue (lesson 5.2): take a node
from the front, visit it, and add its children at the back.

```python
# level.py
from collections import deque
from collections.abc import Iterator

from tree import Node


def level_order(root: Node | None) -> Iterator[str]:
    queue = deque([root] if root else [])
    while queue:
        node = queue.popleft()
        yield node.name
        for child in (node.left, node.right):
            if child:
                queue.append(child)
```

```python
>>> from level import level_order
>>> from walks import menu
preorder:  mocha chai brownie latte scone tea
inorder:   brownie chai latte mocha scone tea
postorder: brownie latte chai tea scone mocha
>>> list(level_order(menu))
['mocha', 'chai', 'scone', 'brownie', 'latte', 'tea']
```

(Importing `walks` runs its prints too.) A heap's list is exactly its tree in level order. The same
queue idea becomes **breadth-first search** on graphs in lesson 16.2.

## Try it

Write `height(node)`, the depth of the deepest node, with a postorder walk: a node's height is 1 more
than the bigger of its children's heights. Make an empty tree's height −1, so that a single node has
height 0.

Check your work: `height(menu)` is 2, `height(Node("tea"))` is 0 and `height(None)` is −1.

## Common mistakes

- **Treating inorder as "sorted".** It gives sorted order only for search trees.
- **Counting height in nodes in one place and in steps in another.** This course counts steps: a
  single node has height 0.
- **Forgetting the `None` check.** Every recursive walk needs an empty-tree base case.
- **Walking a very deep tree recursively.** Python's default limit of 1000 calls (lesson 7.2) can be
  reached; use an explicit stack or queue.

## Recap

- A tree has one root; every other node has one parent, and leaves have no children.
- Depth counts steps down from the root; height is the depth of the deepest node.
- In a binary tree each node has at most a left and a right child, linked by fields.
- Preorder visits a node first, postorder last, inorder between its two subtrees.
- Level order visits row by row with a queue.

**You now know how to talk about a tree and walk through one.** Next, lesson 13.2 builds a tree that
keeps the menu sorted by price.
