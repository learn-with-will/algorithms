---
slug: tries
title: "Tries"
topic: strings
kind: task
summary: "Kiosk autocomplete: typing la lists latte and lavender tea. Build a trie, a tree of letters made from dicts, to insert, look up and list words by prefix."
goal: "Build a trie with insert, look-up and list-by-prefix, explain why a prefix lookup costs O(length of the prefix), and compare it with sorting plus bisect."
requires: [rabin-karp, trees, bisect-module]
aliases: []
tags: [strings, trie, trees, autocomplete]
related: [trees, bisect-module, hash-tables]
---
## Why you need it

> **Key idea:** a **trie** stores words letter by letter, so words that **start alike share a path**.

The self-order kiosk suggests drinks as the customer types: after "la" it shows latte and lavender
tea. A hash table (lesson 6.1) answers "is this exact word on the menu?" but can't list everything
that starts with "la". A **trie** (from "retrieval", usually said "try") is a tree where each edge is
one letter. Every word is a path from the root, and every word with a given prefix sits below the
node that prefix leads to.

## A tree of letters

> **Key idea:** each node maps **next letter → child node**, and marks whether a **whole word** ends there.

![A trie for tea, teacake, tart and toast](images/menu-trie.svg)

"tea" and "teacake" share the path t, e, a. The a is marked as the end of a word, so "tea" is
stored even though the path carries on. Each node keeps a dict of children, like the adjacency lists
in lesson 16.1, and a flag for "a word ends here":

```python
# trie.py
from collections.abc import Iterable


class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        self.is_word = False


class Trie:
    """A tree of letters: words that share a start share a path."""

    def __init__(self, words: Iterable[str] = ()) -> None:
        self.root = TrieNode()
        for word in words:
            self.insert(word)

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True
```

`setdefault` returns the child for `ch`, creating an empty one first if it's missing. Inserting a
word of length p takes **O(p)**, however many words are already stored.

## Looking up

> **Key idea:** follow the letters from the root; a missing child means **no such word or prefix**.

```python
# trie.py (continued)

    def _walk(self, prefix: str) -> TrieNode | None:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def contains(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_word
```

The `is_word` check matters: "tea" leads to a node in a trie holding "teacake", but it's only a word
if it was inserted.

## Listing by prefix

> **Key idea:** walk to the prefix's node, then collect **every word below it** with a depth-first search.

```python
# trie.py (continued)

    def with_prefix(self, prefix: str) -> list[str]:
        """Every word that starts with prefix, in alphabetical order."""
        start = self._walk(prefix)
        found: list[str] = []

        def collect(node: TrieNode, word: str) -> None:
            if node.is_word:
                found.append(word)
            for ch in sorted(node.children):
                collect(node.children[ch], word + ch)

        if start is not None:
            collect(start, prefix)
        return found
```

```python
>>> from trie import Trie
>>> menu = Trie(["latte", "lavender tea", "lemon cake", "tea", "teacake", "tart", "toast"])
>>> menu.with_prefix("la")
['latte', 'lavender tea']
>>> menu.with_prefix("te")
['tea', 'teacake']
>>> menu.contains("tea"), menu.contains("teac"), menu.with_prefix("x")
(True, False, [])
```

Finding the prefix's node is **O(p)** for a prefix of length p, whether the menu has ten words or a
million. Collecting the results costs time proportional to the letters below that node.

## Trie or sorted list?

> **Key idea:** a **sorted list with bisect** also finds every word with a prefix; the trie wins when there are many words and many lookups.

In a sorted list, all words with a prefix sit together, starting where `bisect_left` (lesson 8.3)
would put the prefix itself:

```python
# sorted_prefix.py
from bisect import bisect_left


def with_prefix_sorted(words: list[str], prefix: str) -> list[str]:
    """words must be sorted; the matches form one block starting where prefix would go."""
    i = bisect_left(words, prefix)
    found = []
    while i < len(words) and words[i].startswith(prefix):
        found.append(words[i])
        i += 1
    return found
```

| | Trie | Sorted list + bisect |
|---|---|---|
| Find the prefix | O(p) | O(p log n): log n comparisons of up to p letters |
| Add a word | O(p) | O(n): shift items to keep it sorted |
| Memory | a dict per node: a lot in Python | just the strings |
| Code | a class | a few lines |

For a café menu, the sorted list is simpler and plenty fast. Tries pay off for large, changing word
sets with many prefix lookups: autocomplete over a big dictionary, routing tables, spell checkers.

## Try it

Add a method `common_prefix()` that returns the longest prefix shared by every stored word. Walk down
from the root while the current node has exactly one child and no word ends there.

Check your work: `Trie(["latte", "lavender tea"]).common_prefix()` is `'la'`, and for the full menu
above it's `''`.

## Common mistakes

- **Forgetting the end-of-word mark.** Without `is_word`, "teac" would look like a stored word.
- **Using a mutable default like `words=[]`.** Default values are shared between calls; use `()`.
- **Building strings by `+` in a deep trie.** Fine for short words; for long ones, collect letters in
  a list and join.
- **Reaching for a trie for exact look-ups.** A `set` or `dict` is simpler and faster for those.

## Recap

- A trie stores words as paths of letters from a root; shared prefixes share nodes.
- Each node holds a dict of children and an end-of-word mark.
- Insert and look-up take O(p) for a word or prefix of length p.
- Listing by prefix walks to the prefix's node, then collects the words below it.
- A sorted list with bisect also does prefix search, with less memory and simpler code.

**You now know four tools for working with text.** Next, chapter 24 asks what to do when no fast
algorithm is known, and how to approach a problem you've never seen.
