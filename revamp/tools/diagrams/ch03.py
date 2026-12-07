"""Chapter 3 diagrams: list insert shifting, two pointers, sliding window."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from strip import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 3.1 insert at position 1 shifts the later items right
before = ['1041', '1042', '1043', '1044', '1045', '']
write(os.path.join(IMG, 'list-insert-shift.svg'), [
    dict(label='before', cells=before, hl={5: 'faded'}, note='Five orders and one spare slot.', note_tone='muted'),
    dict(label='shift', cells=['1041', '', '1042', '1043', '1044', '1045'],
         hl={1: 'faded', 2: 'amber', 3: 'amber', 4: 'amber', 5: 'amber'},
         note='Four items move one slot right, starting from the end.', note_tone='amber'),
    dict(label='insert', cells=['1041', '1099', '1042', '1043', '1044', '1045'], hl={1: 'green'},
         note='Now order 1099 fits at position 1.', note_tone='green'),
], 'A list of five orders with one spare slot. The orders at positions 1 to 4 each move one slot to the right, '
   'then the new order 1099 goes into position 1.',
    heading='insert(1, 1099): everything after position 1 moves first')

# 3.3 two pointers on sorted prices, computed by running the algorithm
prices = [180, 220, 250, 300, 350, 420, 480]
target = 650
cells = [f'{p / 100:.2f}' for p in prices]
rows = []
left, right = 0, len(prices) - 1
step = 1
while left < right:
    total = prices[left] + prices[right]
    hl = {i: 'faded' for i in range(len(prices)) if i < left or i > right}
    if total == target:
        hl[left] = hl[right] = 'green'
        note, tone = f'{total / 100:.2f}: exactly the card. Found.', 'green'
    elif total < target:
        hl[left], hl[right] = 'blue', 'grey'
        note, tone = f'{total / 100:.2f} is too small, so left steps right.', 'blue'
    else:
        hl[left], hl[right] = 'grey', 'red'
        note, tone = f'{total / 100:.2f} is too big, so right steps left.', 'red'
    rows.append(dict(label=f'step {step}', cells=cells, hl=hl, index=False,
                     ptr={left: ('left', 'blue'), right: ('right', 'red')}, note=note, note_tone=tone))
    if total == target:
        break
    if total < target:
        left += 1
    else:
        right -= 1
    step += 1
write(os.path.join(IMG, 'two-pointers-gift-card.svg'), rows,
      'Seven sorted prices from 1.80 to 4.80 with left and right pointers. Six steps: 6.60 too big so right moves; '
      '6.00 too small so left moves; 6.40 too small, left moves; 6.70 too big, right moves; 6.00 too small, left moves; '
      '3.00 plus 3.50 is 6.50, found.',
      heading='A 6.50 gift card: move the pointer that can be ruled out')

# 3.3 sliding window of 3 slots
sales = [3, 5, 2, 8, 6, 4, 7, 9, 3, 1, 2, 4]
k = 3
cells = [str(s) for s in sales]
sums = []
window = sum(sales[:k])
sums.append(window)
for i in range(k, len(sales)):
    window += sales[i] - sales[i - k]
    sums.append(window)
best = max(range(len(sums)), key=lambda s: sums[s])
rows = []
for start in [0, 1, 2, best]:
    hl = {i: 'blue' for i in range(start, start + k)}
    if start == 0:
        note = f'3 + 5 + 2 = {sums[0]}'
    else:
        note = f'previous + {sales[start + k - 1]} − {sales[start - 1]} = {sums[start]}'
    tone = 'blue'
    if start == best:
        hl = {i: 'green' for i in range(start, start + k)}
        note += ': the best window'
        tone = 'green'
    if start > 0:
        hl[start - 1] = 'faded'
    rows.append(dict(label='8:50' if start == best else f'8:{start * 10:02d}', cells=cells, hl=hl,
                     window=(start, start + k - 1, 'green' if start == best else 'blue'), note=note, note_tone=tone))
write(os.path.join(IMG, 'sliding-window-sales.svg'), rows,
      'Twelve slots of order counts 3, 5, 2, 8, 6, 4, 7, 9, 3, 1, 2, 4. A window of three slots slides right: '
      '3 plus 5 plus 2 is 10; then plus 8 minus 3 is 15; then plus 6 minus 5 is 16; and so on until 4 plus 7 plus 9 '
      'is 20, the best.',
      heading='A 3-slot window: add the slot that enters, subtract the one that leaves')
print('ch03 diagrams written; best window starts at slot', best, 'sums', sums)
