---
slug: what-is-an-algorithm
title: "Algorithms"
topic: algorithm-basics
kind: concept
summary: "An algorithm is a list of exact steps that turns an input into the right output and always finishes. The café's menu check is your first one."
goal: "Explain what an algorithm is, tell a problem from an instance, and write one algorithm as plain steps, pseudocode and Python."
requires: []
aliases: [problems-and-instances, pseudocode-and-specification]
tags: [algorithms, problems, pseudocode, python]
related: [correctness, counting-steps]
---
## Why you need it

> **Key idea:** a computer can only follow steps that someone has spelled out **exactly**.

Corner Café has a self-service kiosk. Every time a customer taps "add oat milk", the kiosk has to
answer one small question: *is oat milk on today's menu?* A barista answers that by glancing at
the board. A computer can't glance. Somebody has to write down, step by step, how to get from
"today's menu and the word *oat milk*" to "yes" or "no".

That written-down method is an **algorithm**. This course is about the algorithms programmers
reach for again and again: how they work, what they cost, and how to choose between them. Every
example comes from the same café, and every piece of code is in Python and really runs.

## Algorithms

> **Key idea:** an algorithm is a **recipe** precise enough for a machine.

An **algorithm** is a finite list of exact steps that takes some input and produces an output.
Donald Knuth, in *The Art of Computer Programming*, lists five properties that make a method an
algorithm:

| Property | In plain words |
|---|---|
| Finite | It always stops after a limited number of steps. |
| Definite | Every step means exactly one thing. |
| Input | It starts from zero or more given values. |
| Output | It produces at least one result that depends on the input. |
| Effective | Every step is simple enough to actually carry out. |

A kitchen recipe is close, but not quite there. "Add a pinch of salt" is not definite: two cooks
will add different amounts. "Stir until it looks right" is not effective for a machine. An
algorithm leaves no room for guessing.

> **You might think:** an algorithm is a program.
>
> **Actually:** a program is one way to *write down* an algorithm. The same algorithm can be
> written in Python, in Java, in plain English or on a napkin. The steps are the algorithm; the
> language is only the notation.

## Problems and instances

> **Key idea:** a **problem** is the general question; an **instance** is one particular case of it.

The kiosk's question, written as a problem, is:

- **Input:** a list of menu items and one item name.
- **Output:** `True` if the name is in the list, `False` if it isn't.

One instance of this problem is the list `["espresso", "latte", "oat milk"]` with the name
`"oat milk"`. Another is an empty list with the name `"latte"`. There are endlessly many instances,
and an algorithm for the problem must give the right answer for **every** one of them, including
odd ones like the empty list. An algorithm that works on the three menus you tried is not yet an
algorithm you can trust; lesson 1.2 shows how to gain that trust.

## Writing it down

> **Key idea:** the same steps can be written as plain words, **pseudocode** or code.

In plain words: look at the menu items one by one; if one of them equals the name, answer yes; if
you reach the end without a match, answer no.

**Pseudocode** is the same thing in a short, code-like form that ignores the details of any one
language. Books and interviews use it so that everyone can read it:

```text
CONTAINS(items, name)
    for each item in items
        if item = name
            return true
    return false
```

And in Python:

```python
# menu.py
def contains(items: list[str], name: str) -> bool:
    for item in items:
        if item == name:
            return True
    return False


menu = ["espresso", "latte", "flat white", "oat milk"]
print(contains(menu, "oat milk"))
print(contains(menu, "chai"))
print(contains([], "latte"))
```

Run it with `python menu.py`:

```text
True
False
False
```

The type hints (`list[str]`, `-> bool`) describe the input and the output, the same two things
the problem statement names. Python ignores them when it runs the code; they are there for
readers and for checking tools.

Python already has this algorithm built in: `"oat milk" in menu` gives the same answer. You will
use `in` in real code. Writing the loop yourself shows you what `in` *does* on a list. That matters as
soon as the menu gets long, because the answer takes longer the more items there are (lesson 2.1
counts exactly how much longer).

## A very old algorithm

> **Key idea:** algorithms are older than **computers**.

One of the oldest known algorithms is in Euclid's *Elements*, written around 300 BC. It finds the
greatest common divisor (GCD) of two whole numbers: the largest number that divides both exactly.

The café needs it more often than you'd think. The bakery delivered 84 croissants and 60 muffins.
The café wants to lay them out on identical trays, every tray holding the same mix, using as many
trays as possible. The number of trays is the GCD of 84 and 60:

```python
# trays.py
def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


trays = gcd(84, 60)
print(trays, "trays of", 84 // trays, "croissants and", 60 // trays, "muffins")
```

`python trays.py` prints:

```text
12 trays of 7 croissants and 5 muffins
```

Here is what the loop does with `a` and `b` (`%` is the remainder after division):

| Pass | a | b | a % b |
|---|---|---|---|
| 1 | 84 | 60 | 24 |
| 2 | 60 | 24 | 12 |
| 3 | 24 | 12 | 0 |
| end | 12 | 0 | |

Check it against the five properties. Every step is definite and effective (one remainder, one
swap). It is **finite** because `b` gets smaller on every pass and can never drop below zero, so
the loop must stop. That kind of argument, "something shrinks every time and can't shrink
forever", is how you show that a loop ends.

## Common mistakes

- **Forgetting the odd instances.** An empty menu, a single item, the name at the very start or
  very end: an algorithm must handle all of them, not just the case you pictured.
- **Steps a machine can't follow.** "Check whether it's on the menu" is a goal, not a step. Keep
  breaking it down until each step is one comparison or one assignment.
- **A loop with no way out.** If nothing in the loop moves it towards the end, it may run forever,
  and then it is not an algorithm at all.

## Recap

- An algorithm is a finite list of exact steps that turns an input into an output.
- Knuth's five properties: finite, definite, input, output, effective.
- A problem is the general question; an instance is one case, and the algorithm must handle all of them.
- Plain words, pseudocode and Python are three notations for the same algorithm.
- To show a loop ends, find something that shrinks on every pass and can't shrink forever.

**You now know what an algorithm is and how to write one down.** Next, lesson 1.2 shows how to
tell whether an algorithm is actually right.
