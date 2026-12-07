"""Chapter 8 diagrams: binary search steps (computed by running the search)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from strip import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

prices = [120, 150, 180, 210, 250, 280, 300, 320, 340, 360, 390, 420, 450, 480, 520]
target = 390
rows = []
low, high, step = 0, len(prices) - 1, 1
while low <= high:
    mid = (low + high) // 2
    hl = {i: 'faded' for i in range(len(prices)) if i < low or i > high}
    if prices[mid] == target:
        hl[mid], verdict, tone = 'green', 'found', 'green'
    elif prices[mid] < target:
        hl[mid], verdict, tone = 'amber', 'too small, so low = mid + 1', 'amber'
    else:
        hl[mid], verdict, tone = 'red', 'too big, so high = mid - 1', 'red'
    ptr = {low: ('low', 'blue'), high: ('high', 'blue')}
    ptr[mid] = ('mid', tone)
    rows.append(dict(label=f'step {step}', cells=[str(p) for p in prices], index=step == 1, hl=hl, ptr=ptr,
                     note=f'low {low}, high {high}, mid {mid}: {prices[mid]} is {verdict}', note_tone=tone))
    if prices[mid] == target:
        break
    if prices[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
    step += 1
assert len(rows) == 4
write(os.path.join(IMG, 'binary-search-steps.svg'), rows,
      'Fifteen sorted prices from 120 to 520. Step 1: low 0, high 14, mid 7 holds 320, too small. Step 2: low 8, '
      'high 14, mid 11 holds 420, too big. Step 3: low 8, high 10, mid 9 holds 360, too small. Step 4: low 10, '
      'high 10, mid 10 holds 390, found.',
      heading='Searching for 390: half the range goes each step')

# 8.4 the yes/no answers flip once
minutes = [4, 2, 6, 3, 5, 2, 7, 4, 3, 6, 2, 5]


def baristas_needed(limit):
    needed, load = 1, 0
    for m in minutes:
        if load + m > limit:
            needed, load = needed + 1, 0
        load += m
    return needed


limits = list(range(14, 26))
needed = [baristas_needed(L) for L in limits]
first_yes = next(i for i, n in enumerate(needed) if n <= 3)
assert limits[first_yes] == 18
tone = {i: ('green' if n <= 3 else 'red') for i, n in enumerate(needed)}
write(os.path.join(IMG, 'answer-search-flip.svg'), [
    dict(label='limit', cells=[str(L) for L in limits], index=False, hl=tone, ptr={first_yes: ('answer', 'green')}),
    dict(label='needed', cells=[str(n) for n in needed], index=False, hl=tone,
         note='Red: more than 3 baristas needed. Green: 3 are enough. It flips once.', note_tone='muted'),
], 'Limits from 14 to 25 minutes. For 14 to 17 the check says no, four baristas are needed. From 18 upwards '
   'it says yes, three are enough. The first yes, 18, is the answer.',
    heading='Is the limit enough for 3 baristas?')
print('ok')
