"""Chapter 10 diagrams: Lomuto partition swaps, computed by running the partition."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from strip import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

items = [52, 31, 47, 18, 66, 25, 40]
low, high = 0, len(items) - 1
pivot = items[high]


def colours(i, upto):
    hl = {high: 'amber'}
    for k in range(low, i):
        hl[k] = 'green'
    for k in range(i, upto):
        hl[k] = 'red'
    return hl


rows = [dict(label='start', cells=[str(x) for x in items], hl={high: 'amber'}, ptr={high: ('pivot', 'amber')},
             note=f'Pivot {pivot}. The green block of smaller items starts empty.', note_tone='muted')]
i = low
for j in range(low, high):
    if items[j] < pivot:
        moved, out = items[j], items[i]
        items[i], items[j] = items[j], items[i]
        i += 1
        note = (f'{moved} < {pivot}: swap it into the block' + (f' (it trades places with {out}).' if out != moved
                                                                  else '.'))
        rows.append(dict(label=f'j = {j}', cells=[str(x) for x in items], index=False, hl=colours(i, j + 1),
                         ptr={j: ('j', 'blue')}, note=note, note_tone='green'))
items[i], items[high] = items[high], items[i]
final_hl = {k: 'green' for k in range(low, i)}
final_hl.update({k: 'red' for k in range(i + 1, high + 1)})
final_hl[i] = 'amber'
rows.append(dict(label='place', cells=[str(x) for x in items], index=True, hl=final_hl, ptr={i: ('pivot', 'amber')},
                 note=f'Swap the pivot in after the block: {pivot} is now in its final place, {i}.',
                 note_tone='amber'))
assert items == [31, 18, 25, 40, 66, 47, 52]
write(os.path.join(IMG, 'lomuto-partition.svg'), rows,
      'Seven sales figures partitioned around the last one, 40. 31, 18 and 25 are each swapped into a growing '
      'block at the front. Finally 40 swaps into position 3, with smaller items to its left and bigger ones to '
      'its right.',
      heading='Lomuto partition around 40')
print('ok')
