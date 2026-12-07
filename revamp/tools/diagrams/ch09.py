"""Chapter 9 diagrams: insertion sort steps, merge sort splitting and merging, the n log n recursion tree."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402
from strip import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 9.2 insertion sort, computed
items = [450, 320, 680, 360, 290]
rows = [dict(label='start', cells=[str(x) for x in items], hl={0: 'green'},
             note='The first item on its own is already a sorted part.', note_tone='muted')]
for i in range(1, len(items)):
    item = items[i]
    j = i - 1
    shifted = []
    while j >= 0 and items[j] > item:
        items[j + 1] = items[j]
        shifted.append(items[j])
        j -= 1
    items[j + 1] = item
    hl = {k: 'green' for k in range(i + 1)}
    for k in range(j + 2, i + 1):
        hl[k] = 'blue'
    hl[j + 1] = 'amber'
    if shifted:
        note = f'{", ".join(map(str, shifted))} shift right; {item} drops into place {j + 1}.'
    else:
        note = f'{item} is already bigger than everything before it: no shift.'
    rows.append(dict(label=f'take {item}', cells=[str(x) for x in items], index=False, hl=hl, note=note,
                     note_tone='amber'))
assert items == sorted(items)
write(os.path.join(IMG, 'insertion-sort-steps.svg'), rows,
      'Five order totals being insertion sorted. Each row takes the next total and shifts bigger totals right '
      'until it fits, so the sorted part on the left grows by one each row, ending with 290, 320, 360, 450, 680.',
      heading='Insertion sort: the sorted part grows by one each row')

# 9.3 merge sort levels, computed
sales = [52, 31, 47, 18, 66, 25, 40, 12]


def groups_row(groups, label, note, final=False):
    cells, hl = [], {}
    for g, group in enumerate(groups):
        for x in group:
            hl[len(cells)] = 'green' if final else ('blue' if g % 2 == 0 else 'amber')
            cells.append(str(x))
    return dict(label=label, cells=cells, index=False, hl=hl, note=note, note_tone='muted')


levels = [[sales]]
while len(levels[-1]) < len(sales):
    nxt = []
    for g in levels[-1]:
        mid = len(g) // 2
        nxt += [g[:mid], g[mid:]]
    levels.append(nxt)
rows = [groups_row(levels[0], 'start', 'Eight daily sales figures.')]
for k, lv in enumerate(levels[1:], 1):
    rows.append(groups_row(lv, f'split {k}', f'Halve again: {len(lv)} groups of {len(lv[0])}.'))
merged = levels[-1]
k = 1
while len(merged) > 1:
    merged = [sorted(merged[i] + merged[i + 1]) for i in range(0, len(merged), 2)]
    rows.append(groups_row(merged, f'merge {k}', 'Merge neighbouring groups: each comes out sorted.'
                           if len(merged) > 1 else 'One sorted list.', final=len(merged) == 1))
    k += 1
assert merged[0] == sorted(sales)
write(os.path.join(IMG, 'merge-sort-levels.svg'), rows,
      'Eight sales figures split in half three times until each is on its own, then merged back in pairs, '
      'fours and finally all eight, giving 12, 18, 25, 31, 40, 47, 52, 66.',
      heading='Merge sort: split down to single items, then merge back up')

# 9.4 recursion tree of T(n) = 2T(n/2) + n
nodes, edges = {}, []
for level, (label, count) in enumerate([('n', 1), ('n/2', 2), ('n/4', 4), ('n/8', 8)]):
    y = 25 + 70 * level
    span = 430
    for i in range(count):
        x = 30 + span * (i + 0.5) / count
        key = f'{level}-{i}'
        nodes[key] = dict(x=round(x), y=y, label=label, tone='blue' if level < 3 else 'green')
        if level:
            edges.append((f'{level - 1}-{i // 2}', key, None))
    nodes[f'sum{level}'] = dict(x=510, y=y, label='= n', tone='amber')
graph.write(os.path.join(IMG, 'recursion-tree-nlogn.svg'), nodes, edges,
            'A recursion tree. The top call costs n and makes two calls of size n/2, which make four of size n/4, '
            'then eight of size n/8. Each level adds up to n, and there are about log2 n levels, so the total is '
            'n log n.',
            heading='T(n) = 2T(n/2) + n, level by level',
            notes=[('Each level adds up to n. Halving reaches size 1 after about log₂ n levels,', 'muted'),
                   ('so the whole tree costs about n × log₂ n.', 'muted')])
print('ok')
