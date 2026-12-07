"""Chapter 5 diagrams: the monotonic stack answering 'days until a better day'."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from strip import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

sales = [42, 38, 45, 40, 39, 47, 44, 50]
answer = [0] * len(sales)
waiting = []
popped_at = {}
stack_before = {}
for today, amount in enumerate(sales):
    stack_before[today] = list(waiting)
    popped = []
    while waiting and sales[waiting[-1]] < amount:
        day = waiting.pop()
        answer[day] = today - day
        popped.append(day)
    popped_at[today] = popped
    waiting.append(today)

assert stack_before[5] == [2, 3, 4] and popped_at[5] == [4, 3, 2]
write(os.path.join(IMG, 'monotonic-stack-sales.svg'), [
    dict(label='day 5', cells=[str(s) for s in sales], index=True,
         hl={2: 'amber', 3: 'amber', 4: 'amber', 5: 'green', 0: 'faded', 1: 'faded', 6: 'faded', 7: 'faded'},
         ptr={5: ('today', 'green')},
         note='Days 2, 3 and 4 wait on the stack. 47 beats all three, so they pop.', note_tone='amber'),
    dict(label='answer', cells=[str(a) for a in answer], hl={2: 'green', 3: 'green', 4: 'green', 7: 'faded'},
         note='Days to wait for higher sales. Day 7 has no later day, so it stays 0.', note_tone='muted'),
], 'Eight days of sales: 42, 38, 45, 40, 39, 47, 44, 50. On day 5, sales of 47 beat the waiting days 2, 3 '
   'and 4, which get answers 3, 2 and 1. The full answer row is 2, 1, 3, 2, 1, 2, 1, 0.',
    heading='Day 5 settles three waiting days at once')
print('ok', answer)
