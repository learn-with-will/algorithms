---
slug: slow-dictionary
title: "A dictionary that got slow"
topic: hashing
kind: troubleshoot
summary: "Loyalty-card lookups crawl because the card class hashes by tier, so thousands of keys collide. Hash the fields __eq__ compares, and never change a stored key."
goal: "Spot a hash that sends most keys to the same bucket, fix it by hashing the compared fields, and avoid keys that change after storing."
requires: [hash-collisions]
aliases: [hash-table-worst-case-pitfalls]
tags: [fix-it, hashing, dict, performance]
related: [hash-tables, hash-collisions, counting-steps]
---
## What you see

> **Key idea:** doubling the number of cards makes loading them about **four times** slower.

The café's loyalty scheme stores each member's points in a dict keyed by `Card`. Someone wrote the
class so that cards "group by tier":

```python
# card.py
class Card:
    def __init__(self, number: str, tier: str) -> None:
        self.number = number
        self.tier = tier

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Card) and self.number == other.number

    def __hash__(self) -> int:
        return hash(self.tier)  # group cards by tier
```

```python
# load.py
import time

from card import Card

TIERS = ["bronze", "silver", "gold"]
for n in [2000, 4000]:
    start = time.perf_counter()
    points = {Card(str(i), TIERS[i % 3]): 0 for i in range(n)}
    print(f"{n} cards: {time.perf_counter() - start:.3f} s")
```

`python load.py` prints something like:

```text
2000 cards: 0.050 s
4000 cards: 0.200 s
```

Every lookup is slow too. Twice the cards, four times the time: that is the shape of O(n²), not
the O(n) a dict should give.

## Why it happens

> **Key idea:** a hash with only **three** values sends every card to one of three places.

`hash(self.tier)` can only produce three different numbers, one per tier. So about a third of all
cards share each hash, and every card collides with every other card in its tier. The dict must
probe past all of them, comparing with `__eq__` each time. Each new card is compared with every
card already in its tier, so loading n cards takes about n²/6 comparisons: O(n²) (lesson 2.1).

The class isn't wrong, just slow. Equal cards do have equal hashes, which is the rule that keeps
lookups *correct* (lesson 6.1). But hashes should also **spread** keys out, and this one doesn't.

Attackers can cause the same slowdown on purpose. If a server stores user-supplied strings as dict
keys, someone could send thousands of strings that all collide. This attack is called **hash
flooding**. That is why Python's string hashing is randomized: each process picks a secret key,
and hashes are computed with SipHash-1-3:

```python
>>> import sys
>>> sys.hash_info.algorithm
'siphash13'
```

As a side effect, `hash("latte")` changes every time you start Python, and so can the order of a
set of strings. Never rely on it. Setting the `PYTHONHASHSEED` environment variable fixes the key,
which is useful for reproducing a run, but don't do it in production.

## How to fix it

> **Key idea:** hash **exactly** the fields that `__eq__` compares.

`__eq__` compares `number`, so `__hash__` should hash `number`. A frozen dataclass does this for
you:

```python
# card_fixed.py
from dataclasses import dataclass


@dataclass(frozen=True)
class Card:
    number: str
    tier: str
```

With the dataclass, two cards are equal when *both* fields match, and the hash uses both fields.
`load_fixed.py` is `load.py` with the new import:

```python
# load_fixed.py
import time

from card_fixed import Card

TIERS = ["bronze", "silver", "gold"]
for n in [2000, 4000]:
    start = time.perf_counter()
    points = {Card(str(i), TIERS[i % 3]): 0 for i in range(n)}
    print(f"{n} cards: {time.perf_counter() - start:.3f} s")
```

`python load_fixed.py` prints something like:

```text
2000 cards: 0.001 s
4000 cards: 0.002 s
```

Now doubling the cards doubles the time: O(n) again.

The same bug has a cousin: a key that changes **after** it was stored. The dict filed it under its
old hash, so a lookup with the new hash looks in the wrong place:

```python
# mutable_key.py
class Member:
    def __init__(self, number: str) -> None:
        self.number = number

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Member) and self.number == other.number

    def __hash__(self) -> int:
        return hash(self.number)


member = Member("4417")
points = {member: 120}
member.number = "9921"  # card reissued
print(member in points, list(points) == [member])
```

`python mutable_key.py` prints:

```text
False True
```

The member is in the dict, yet `in` says no. The fix is the same: make keys immutable. With
`frozen=True`, assigning to a field raises `FrozenInstanceError`, so this mistake can't happen. To
reissue a card, remove the old key and add a new one.

## Recap

- A hash with few distinct values makes almost every key collide; the dict slows to O(n) per lookup.
- Doubling n and seeing four times the time is the sign of O(n²) work.
- Hash exactly the fields `__eq__` compares; a frozen dataclass does both for you.
- Python randomizes string hashes (SipHash-1-3) against hash flooding, so never rely on set order.
- Never change a key after storing it; keep keys immutable.

**You now know how dict lookups go wrong and how to keep them fast.** Next, lesson 7.1 starts
recursion: functions that call themselves.
