---
slug: hash-collisions
title: "Collisions"
topic: hashing
kind: task
summary: "When two keys share a bucket, a table either chains them in a small list or probes for another free slot. Growing the table keeps both fast."
goal: "Handle collisions with chaining and with open addressing, explain load factor and resizing, and describe what CPython's dict does."
requires: [hash-tables, dynamic-arrays]
aliases: [collision-resolution-by-chaining, open-addressing-and-probing, load-factor-and-dynamic-rehashing]
tags: [hashing, collisions, chaining, open-addressing, load-factor]
related: [hash-tables, slow-dictionary, dynamic-arrays]
---
## Why you need it

> **Key idea:** collisions are **certain**, so a table must plan for them.

In lesson 6.1, `tea` landed in `latte`'s bucket and wiped it out. Better hash functions don't make
this go away. There are far more possible names than buckets, so some names must share one. A table
that stores 5 keys in 8 buckets will very likely see a collision.

There are two classic fixes. Both still use `bucket_for()` from `hashing.py` in lesson 6.1.

## Chaining

> **Key idea:** with **chaining**, each bucket holds a small list of every key that landed there.

A lookup hashes to the right bucket, then checks the few pairs in that bucket's list:

```python
# chained.py
from hashing import bucket_for


class ChainedTable:
    def __init__(self, size: int = 8) -> None:
        self.buckets: list[list[tuple[str, float]]] = [[] for _ in range(size)]
        self.count = 0

    def put(self, name: str, price: float) -> None:
        bucket = self.buckets[bucket_for(name, len(self.buckets))]
        for i, (key, _) in enumerate(bucket):
            if key == name:
                bucket[i] = (name, price)  # new price for a known key
                return
        bucket.append((name, price))
        self.count += 1
        if self.count / len(self.buckets) > 0.75:
            self._grow()

    def get(self, name: str) -> float:
        for key, price in self.buckets[bucket_for(name, len(self.buckets))]:
            if key == name:
                return price
        raise KeyError(name)
```

`[[] for _ in range(size)]` builds a separate list per bucket. `[[]] * size` would make every
bucket the same list, the trap from lesson 3.2.

![Eight buckets numbered 0 to 7. Bucket 0 holds a chain of two pairs, latte then tea. Bucket 2 holds mocha and bucket 6 holds scone. The other buckets are empty.](images/hash-chaining.svg)

## Open addressing

> **Key idea:** with **open addressing**, a key that finds its slot taken **probes** for the next free one.

Every slot holds at most one key. If the home slot is taken by a different key, try the next
slot, wrapping round at the end. This simplest form is called **linear probing**:

```python
# probing.py
from hashing import bucket_for

SIZE = 8
slots: list[tuple[str, float] | None] = [None] * SIZE


def put(name: str, price: float) -> int:
    i = bucket_for(name, SIZE)
    while True:
        entry = slots[i]
        if entry is None or entry[0] == name:
            slots[i] = (name, price)
            return i
        i = (i + 1) % SIZE  # taken by another key: try the next slot


for name, price in [("latte", 3.20), ("mocha", 3.60), ("scone", 2.80), ("tea", 2.50)]:
    print(name, "goes in slot", put(name, price))
```

`python probing.py` prints:

```text
latte goes in slot 0
mocha goes in slot 2
scone goes in slot 6
tea goes in slot 1
```

![Eight slots. latte sits in slot 0. tea also hashes to 0, finds it taken, and moves to slot 1. mocha is in slot 2 and scone in slot 6.](images/hash-probing.svg)

A lookup for `tea` follows the same path: start at slot 0, see `latte`, step to slot 1, found. It
stops at an empty slot, which means "not here". That is why deleting is tricky: emptying a slot
could cut a probe path in two. Real tables leave a marker, often called a **tombstone**, that
lookups step over.

## Load factor and resizing

> **Key idea:** the **load factor** is keys ÷ buckets; keep it low by growing the table.

As a table fills up, chains get longer and probe paths run into each other. The **load factor**
measures how full it is: 6 keys in 8 buckets is a load factor of 0.75.

When the load factor passes a limit, the table makes a bigger array and puts every key in again.
Each key must be hashed again, because `bucket_for()` divides by the new size:

```python
# chained.py (continued)
    def _grow(self) -> None:
        pairs = [pair for bucket in self.buckets for pair in bucket]
        self.buckets = [[] for _ in range(2 * len(self.buckets))]
        for name, price in pairs:
            self.buckets[bucket_for(name, len(self.buckets))].append((name, price))
```

A resize is O(n), but doubling makes it rare, so inserts stay O(1) amortized: the same argument as
`list.append()` in lesson 3.2.

```python
>>> from chained import ChainedTable
>>> table = ChainedTable()
>>> for n in range(7):
...     table.put(f"item{n}", 1.0)
>>> len(table.buckets), table.get("item3")
(16, 1.0)
```

The seventh key pushed the load factor to 7 ÷ 8, past 0.75, so the table grew to 16 buckets.

## What CPython's dict does

> **Key idea:** `dict` uses open addressing, grows at about **two-thirds** full, and keeps insertion order.

CPython's `dict` uses open addressing. Its probe sequence isn't just "the next slot": it mixes in
more bits of the hash at each step, so keys that collide once soon go separate ways. You can watch
it grow by checking its size in memory:

```python
# dict_growth.py
import sys

prices: dict[int, float] = {}
size = sys.getsizeof(prices)
for n in range(1, 100):
    prices[n] = 1.0
    if sys.getsizeof(prices) != size:
        size = sys.getsizeof(prices)
        print("grew when adding key number", n)
```

`python dict_growth.py` prints:

```text
grew when adding key number 1
grew when adding key number 6
grew when adding key number 11
grew when adding key number 22
grew when adding key number 43
grew when adding key number 86
```

The first line is the empty dict getting its first table, with 8 slots. That table holds 5 keys,
about two-thirds of 8, so key 6 triggers a move to 16 slots, which hold 10. After that the table
doubles each time. Since Python 3.7, a `dict` also remembers the order keys were added. It keeps
the entries in a separate array in insertion order, and the hash table stores positions in that
array.

## Try it

Add `delete(name)` to `ChainedTable`. Remove the pair from its bucket's list, lower `count`, and
raise `KeyError` if the name isn't there.

Check your work: put `latte`, `tea` and `mocha`, then delete `latte`. `get("tea")` still returns
2.5, `get("latte")` raises `KeyError`, and `count` is 2. Chaining makes deleting easy; with open
addressing you would need tombstones.

## Common mistakes

- **Building buckets with `[[]] * size`.** Every bucket becomes the same list.
- **Forgetting to rehash on resize.** Keys must move, because the bucket depends on the size.
- **Stopping a probe at a deleted slot.** Use a tombstone so later keys can still be found.
- **Letting the table fill up.** Long chains and probe paths turn O(1) into O(n).

## Recap

- Collisions are certain: more possible keys than buckets.
- Chaining keeps a small list per bucket; open addressing probes for another slot.
- The load factor is keys ÷ buckets; grow the table and rehash before it gets too high.
- Doubling keeps inserts O(1) amortized.
- CPython's `dict` uses open addressing, grows at about two-thirds full and keeps insertion order.

**You now know how hash tables handle collisions.** Next, lesson 6.3 fixes a dictionary whose
lookups crawled because almost every key collided.
