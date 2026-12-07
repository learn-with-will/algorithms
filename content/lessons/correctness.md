---
slug: correctness
title: "Correctness"
topic: algorithm-basics
kind: concept
summary: "Preconditions say what an algorithm assumes, loop invariants explain why it works, and random tests against a simple version catch what you missed."
goal: "State an algorithm's precondition, guard it in code, explain a loop with an invariant, and test it against a slow, obvious version."
requires: [what-is-an-algorithm]
aliases: [correctness-and-loop-invariants, loop-invariant-in-action, guarding-preconditions]
tags: [correctness, invariants, preconditions, testing]
related: [what-is-an-algorithm, binary-search, endless-binary-search]
---
## Why you need it

> **Key idea:** a few successful runs show that code **can** work, not that it **always** does.

The kiosk has a "cheapest drink" button. You wrote the function, tried it on three menus, and it
gave the right answer each time. A week later a customer reports that the button crashed when the
seasonal menu was empty. Another week later, it shows the wrong drink after the prices change.

An algorithm is **correct** when it gives the right output for every instance it is meant to
handle. This lesson gives you three tools for getting there: saying exactly what the algorithm
assumes, explaining *why* each loop works, and testing it against something too simple to be wrong.

## Preconditions and postconditions

> **Key idea:** a precondition is what the algorithm **assumes**; a postcondition is what it promises.

Write the contract before the code:

- **Precondition** (true before it runs): `prices` holds at least one price, in cents.
- **Postcondition** (true when it returns): the result is the smallest value in `prices`.

Python's own `min()` has the same precondition, and it refuses an empty list with
`ValueError: min() iterable argument is empty`. Your function should be just as clear. Check the
precondition first and fail loudly, instead of returning something that looks like an answer:

```python
# cheapest.py
def cheapest(prices: list[int]) -> int:
    if not prices:
        raise ValueError("cheapest() needs at least one price")
    best = prices[0]
    for price in prices[1:]:
        if price < best:
            best = price
    return best
```

This is called **guarding** the precondition. Without the guard, `prices[0]` would raise an
`IndexError` with a message about indexes, and whoever reads it has to work out what went wrong.

Don't use `assert` for this. Python skips `assert` statements when it runs with the `-O` option,
so the guard would silently disappear. Keep `assert` for tests and for your own sanity checks.

## Loop invariants

> **Key idea:** a loop invariant is a sentence that is **true** every time the loop reaches its top.

Why does `cheapest()` work? Because this sentence stays true the whole time:

> **Invariant:** `best` is the smallest of the prices looked at so far.

To use an invariant, you check three things:

1. **Start.** Before the first pass, the only price looked at is `prices[0]`, and `best` is
   `prices[0]`. True.
2. **Keep.** Suppose it is true at the top of a pass. The pass looks at one more price; if that
   price is smaller, `best` becomes it, otherwise `best` stays. Either way it is still the
   smallest of the prices looked at so far. True again.
3. **End.** The loop stops after the last price. Now "looked at so far" means "all of them", so
   the invariant says `best` is the smallest price, which is exactly the postcondition.

You can watch it hold:

```python
# trace.py
prices = [350, 280, 420, 260]
best = prices[0]
print(f"start:     best = {best}")
for price in prices[1:]:
    if price < best:
        best = price
    print(f"after {price}: best = {best}")
```

`python trace.py` prints:

```text
start:     best = 350
after 280: best = 280
after 420: best = 280
after 260: best = 260
```

At every line, `best` is the smallest number seen up to that point. Later lessons use invariants
to explain binary search (8.1), partitioning (10.1) and heaps (12.1). When a loop is tricky, the
invariant is the clearest way to say what it does.

> **You might think:** an invariant also proves that the loop stops.
>
> **Actually:** stopping is a separate question. A `for` loop over a list stops by itself; a
> `while` loop needs something that shrinks on every pass, as in Euclid's algorithm (lesson 1.1).

## Testing against a simple version

> **Key idea:** compare your algorithm with a version that is too **simple** to be wrong, on many random inputs.

For almost every problem in this course there is a slow but obvious way to get the answer. For the
cheapest price, sorting the list and taking the first item is obviously right (and slower, as
chapter 9 shows). So generate lots of random menus and compare:

```python
# test_cheapest.py
import random

from cheapest import cheapest

random.seed(1)
for _ in range(1000):
    size = random.randint(1, 20)
    prices = [random.randint(100, 900) for _ in range(size)]
    assert cheapest(prices) == sorted(prices)[0], prices
print("1000 random menus: all correct")
```

`python test_cheapest.py` prints:

```text
1000 random menus: all correct
```

`random.seed(1)` makes the "random" menus the same on every run, so a failure can be repeated.
The `, prices` part of the `assert` prints the menu that failed, which is the instance you need
to debug. Random tests find the cases you didn't think of: lists of one, repeated prices, the
smallest price at the end.

Tests and invariants work together. A test can show that a bug *exists*, but a thousand passing
tests can't show that none exists; the invariant explains why the code is right for every input.
The projects in this course use both.

## Common mistakes

- **Returning a fake answer for bad input.** Returning `0` or `-1` for an empty menu looks like a
  real price. Raise an error, or make the "no answer" case part of the postcondition.
- **An invariant that is true but useless.** "`best` is a number" is true at every step, but it
  says nothing about the result. A good invariant turns into the postcondition at the end.
- **Testing only the inputs you thought of.** Hand-picked tests miss exactly the cases you didn't
  imagine. Add random inputs compared against a simple version.
- **Random tests without a seed.** Without `random.seed()`, a failure may never come back.

## Recap

- An algorithm is correct when it gives the right output for every instance it promises to handle.
- Preconditions state what it assumes; guard them with a clear error, not with `assert`.
- A loop invariant is true at the top of every pass; check start, keep and end.
- At the end of the loop, a good invariant becomes the postcondition.
- Random tests against a simple, obviously right version find the cases you didn't imagine.

**You now know how to argue that an algorithm is right and how to test it.** Next, chapter 2
measures how long an algorithm takes, starting with lesson 2.1.
