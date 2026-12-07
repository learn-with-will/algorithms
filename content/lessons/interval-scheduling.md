---
slug: interval-scheduling
title: "Interval scheduling"
topic: greedy
kind: task
summary: "Fit the most events into one room: sort by end time and take each one that fits. See why shortest-first and earliest-start look right but fail."
goal: "Solve interval scheduling greedily by earliest end time in O(n log n), argue why it's correct, and break two wrong greedy orders with counterexamples."
requires: [greedy-algorithms]
aliases: [activity-selection-problem]
tags: [greedy, intervals, scheduling, sorting]
related: [greedy-algorithms, greedy-change-fails]
---
## Why you need it

> **Key idea:** some problems are **greedy-friendly**, but only if you pick the **right** greedy rule.

The café's back room hosts one event at a time, and this week eleven groups asked for it. Each
booking has a start and end hour, and two bookings clash if they overlap. The manager wants to say
yes to as many groups as possible. This is the **interval scheduling** problem, also called
**activity selection**. A greedy algorithm solves it, but of the three obvious rules only one works.

## The bookings

> **Key idea:** a booking is an **interval** from a start to an end; touching ends don't clash.

An event from 10 to 12 and one from 12 to 14 can both happen: the first is over when the second
starts. Hours are whole numbers to keep the example small:

```python
# bookings.py
type Booking = tuple[str, int, int]  # (event, start hour, end hour)

REQUESTS: list[Booking] = [
    ("yoga", 9, 11), ("book club", 10, 12), ("chess", 11, 13), ("knitting", 12, 16),
    ("tutoring", 13, 14), ("choir", 14, 16), ("poetry", 15, 17), ("film", 16, 18),
    ("baby group", 9, 10), ("quiz", 17, 19), ("art class", 10, 15),
]
```

## Earliest end first

> **Key idea:** sort by **end time**; take each event that starts **after the last one taken ends**.

The rule: of the events still possible, take the one that **ends first**. It leaves the room free as
early as possible for everything else. After sorting by end time, one pass is enough. Keep the hour
the room is free from, and take an event if it starts at or after that hour:

```python
# bookings.py (continued)


def book_room(requests: list[Booking]) -> list[Booking]:
    """Earliest end first: take each event that starts after the last one ends."""
    chosen = []
    free_from = 0
    for event in sorted(requests, key=lambda e: e[2]):
        _, start, end = event
        if start >= free_from:
            chosen.append(event)
            free_from = end
    return chosen
```

```python
>>> from bookings import REQUESTS, book_room
>>> book_room(REQUESTS)
[('baby group', 9, 10), ('book club', 10, 12), ('tutoring', 13, 14), ('choir', 14, 16), ('film', 16, 18)]
```

![The back room's bookings, earliest end first](images/back-room-bookings.svg)

Five events, and no schedule fits more. Sorting costs **O(n log n)** and the pass is O(n).

## Why it's right

> **Key idea:** swapping in the event that **ends first** never makes a schedule worse.

Here is the exchange argument from lesson 19.1. Take any best schedule and look at its first event.
The greedy first event ends no later, because it ends earliest of all. Swap it in: it can't clash
with the second event, which started after the old first one ended. The schedule has the same size,
and it starts with the greedy choice.

What's left is the same problem on the events that start after the greedy event ends, and the same
swap works there. Step by step, any best schedule turns into the greedy one without losing an event,
so the greedy schedule is as large as the best.

## Two rules that fail

> **Key idea:** one **counterexample** is enough to sink a greedy rule.

Two other rules sound just as sensible:

- **Shortest first.** Short events use little time, so take them first?
- **Earliest start first.** Fill the morning, then carry on?

On this week's requests all three rules happen to book five events. Small examples break the other
two:

![Two greedy orders that fail](images/greedy-order-traps.svg)

A short event can sit across the gap between two longer ones and block both. An early event can be
long enough to block everything after it. In both cases earliest end first books two. When you try a
greedy rule, hunt for a small example like these before you trust it.

## Try it

The room needs an hour of cleaning after each event. Write `book_room_with_cleaning(requests, gap)`,
where the next event may start only `gap` hours after the last one ends. Earliest end first is still
correct, because adding the gap to every event's end gives the plain problem.

Check your work: `book_room_with_cleaning(REQUESTS, 1)` books baby group, chess, choir and quiz.

## Common mistakes

- **Sorting by start time or length.** Only the end time gives a correct greedy rule here.
- **Treating touching events as a clash.** An event ending at 12 and one starting at 12 both fit;
  use `start >= free_from`, not `>`.
- **Checking only against the last event added.** That works **only** because events are sorted by
  end; in any other order you'd have to check them all.
- **Expecting it to maximise hours used.** It maximises the **number** of events; filling the most
  hours is a different problem.

## Recap

- Interval scheduling picks the most events that don't overlap.
- Greedy by earliest end time solves it in O(n log n).
- An exchange argument shows the earliest-ending event can start some best schedule.
- Shortest first and earliest start first both fail on small counterexamples.
- Always look for a counterexample before trusting a greedy rule.

**You now know how to book a room greedily, and how to test a greedy rule.** Next, lesson 19.3 uses a
greedy algorithm and a heap to shrink the order log with Huffman coding.
