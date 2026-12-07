---
slug: hash-tables
title: "Hash tables"
topic: hashing
kind: task
summary: "A hash function turns a key into a bucket number, so a lookup goes straight to one bucket. That is how dict and set find keys in O(1) on average."
goal: "Explain how a hash function picks a bucket, use dict, set and Counter for fast lookups, and choose keys that are hashable."
requires: [arrays]
aliases: [hash-function-principles]
tags: [hashing, dict, set, hash-tables]
related: [hash-collisions, slow-dictionary, arrays]
---
## Why you need it

> **Key idea:** searching a list for a name is O(n); a **hash table** jumps straight to it.

The till looks up a price by item name hundreds of times a day. With a list of `(name, price)`
pairs it has to compare names one by one until it finds the right one: O(n) per lookup.

An array (lesson 3.1) can read slot 500 in O(1), but only if you know the number 500. A **hash
table** gives every key a number of its own, called its bucket, and stores the item in that slot.
Python's `dict` and `set` are hash tables, and they are the most used data structures in the
language.

## Hash functions

> **Key idea:** a **hash function** turns a key into a number; the same key always gives the same number.

A hash function mixes every part of the key into one number. This simple one treats a name as a
number in base 31, kept below 2³²:

```python
# hashing.py
def simple_hash(text: str) -> int:
    """A teaching hash: mixes every character into one number."""
    h = 0
    for ch in text:
        h = (h * 31 + ord(ch)) % 2**32
    return h


def bucket_for(text: str, size: int) -> int:
    return simple_hash(text) % size
```

`bucket_for()` keeps only the remainder after dividing by the number of buckets, so the result is a
valid slot number. With 8 buckets:

```python
# buckets.py
from hashing import bucket_for, simple_hash

for name in ["latte", "mocha", "cappuccino", "muffin", "scone"]:
    print(f"{name:<11}hash {simple_hash(name):>10}   bucket {bucket_for(name, 8)}")
```

`python buckets.py` prints:

```text
latte      hash  102745168   bucket 0
mocha      hash  104069050   bucket 2
cappuccino hash  182127763   bucket 3
muffin     hash 3231769485   bucket 5
scone      hash  109264406   bucket 6
```

A good hash function has two jobs. It must be **consistent**: the same key gives the same number
every time, or you could never find the key again. And it should **spread** keys evenly, so they
don't pile into a few buckets.

## A tiny table

> **Key idea:** store the **key** with its value, so a lookup can check it found the right one.

Put each `(name, price)` pair in the slot its name hashes to:

```python
# price_table.py
from hashing import bucket_for

SIZE = 8
slots: list[tuple[str, float] | None] = [None] * SIZE


def put(name: str, price: float) -> None:
    slots[bucket_for(name, SIZE)] = (name, price)


def get(name: str) -> float:
    entry = slots[bucket_for(name, SIZE)]
    if entry is None or entry[0] != name:
        raise KeyError(name)
    return entry[1]
```

Both functions do the same small amount of work however many items there are: hash the name,
compute one remainder, read one slot. But watch what happens with one more item:

```python
# main.py
from price_table import get, put

put("latte", 3.20)
put("mocha", 3.60)
put("scone", 2.80)
print("latte costs", get("latte"))
put("tea", 2.50)  # lands in latte's bucket
try:
    print("latte costs", get("latte"))
except KeyError as err:
    print("latte is lost:", err)
```

`python main.py` prints:

```text
latte costs 3.2
latte is lost: 'latte'
```

![Eight buckets numbered 0 to 7. First row: latte in bucket 0, mocha in bucket 2, scone in bucket 6. Second row: tea also hashes to bucket 0 and overwrites latte.](images/hash-buckets.svg)

`tea` hashes to bucket 0, just like `latte`, and overwrote it. Two keys in one bucket is called a
**collision**, and every real hash table must handle it. Lesson 6.2 shows how.

## dict and set

> **Key idea:** `dict` and `set` are hash tables with collisions handled: lookups are O(1) **on average**.

| Operation | `list` | `dict` or `set` |
|---|---|---|
| `x in items` | O(n) | O(1) on average |
| read a value by key | O(n) search | O(1) on average |
| add or remove a key | O(n) to find it first | O(1) on average |

"On average" matters. If many keys land in the same bucket, lookups slow down, and lesson 6.3 shows
how that can happen. With Python's own hash functions it is rare. The gap is huge in practice:

```python
# lookup.py
import time

names = [f"item{i}" for i in range(100_000)]
as_set = set(names)
for label, items in [("list", names), ("set", as_set)]:
    start = time.perf_counter()
    for _ in range(200):
        "item99999" in items
    print(f"200 lookups in a {label}: {time.perf_counter() - start:.6f} s")
```

`python lookup.py` prints something like:

```text
200 lookups in a list: 0.257000 s
200 lookups in a set: 0.000014 s
```

## What can be a key

> **Key idea:** a key must be **hashable**: its hash never changes while it is stored.

Python's own immutable types are hashable: `str`, `int`, `float`, `bool`, and tuples of hashable
values. Lists, dicts and sets can change, so they can't be keys:

```python
>>> prices = {("latte", "large"): 3.80}
>>> prices[("latte", "large")]
3.8
>>> prices[["latte", "large"]]
Traceback (most recent call last):
  ...
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

For your own classes, one rule matters: **objects that are equal must have equal hashes**. The
easiest way to get both right is a frozen dataclass, which builds `__eq__` and `__hash__` from the
same fields:

```python
# item.py
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    size: str
```

```python
>>> from item import Item
>>> stock = {Item("latte", "large"): 12}
>>> stock[Item("latte", "large")]
12
```

Two separate `Item` objects with the same fields count as the same key.

## Counting with Counter

> **Key idea:** `collections.Counter` is a dict that **counts** things for you.

To find today's best sellers, count each item in one pass:

```python
>>> from collections import Counter
>>> today = ["latte", "mocha", "latte", "tea", "mocha", "latte"]
>>> Counter(today).most_common(2)
[('latte', 3), ('mocha', 2)]
```

Each count is a dict update, O(1) on average, so counting n orders is O(n).

## Try it

The owner wants to know which menu items nobody ordered today.

1. Start from `menu = ["latte", "mocha", "cappuccino", "muffin", "scone"]` and the `today` list above.
2. Use sets to find the menu items that are not in `today`, and sort the result.

Check your work: the answer is `['cappuccino', 'muffin', 'scone']`. Each `in` check on a set is
O(1) on average, so this stays fast for long lists.

## Common mistakes

- **Searching a list in a loop.** If you check `x in items` often, turn `items` into a set once.
- **Using a list as a key.** Use a tuple instead: `("latte", "large")`.
- **Defining `__eq__` without `__hash__`.** Python then makes the class unhashable. Use a frozen
  dataclass, or hash the same fields `__eq__` compares.
- **Calling lookups O(1) always.** They are O(1) on average; lesson 6.3 shows the bad case.

## Recap

- A hash function turns a key into a number; the remainder picks a bucket.
- Good hash functions are consistent and spread keys evenly.
- Tables store the key with the value so lookups can check they found the right entry.
- `dict` and `set` give O(1) lookups, inserts and deletes on average.
- Keys must be hashable; equal objects must have equal hashes.

**You now know what a hash table does and how Python uses it.** Next, lesson 6.2 handles the case
where two keys share one bucket.
