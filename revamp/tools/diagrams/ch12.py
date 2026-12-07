"""Chapter 12 diagrams: a heap as a tree and a list, push (sift up) and pop (sift down) steps."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bintree import N, write as write_tree  # noqa: E402
from strip import write as write_strip  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

pickups = ['12:05', '12:15', '12:10', '12:40', '12:20', '12:30', '12:25']
assert all(pickups[(i - 1) // 2] <= pickups[i] for i in range(1, len(pickups)))


def tree(items, i=0, tones=None):
    if i >= len(items):
        return None
    tones = tones or {}
    return N(items[i], tree(items, 2 * i + 1, tones), tree(items, 2 * i + 2, tones),
             tone=tones.get(i, 'green' if i == 0 else 'grey'), sub=f'[{i}]')


# 12.1 the heap as a tree with list positions
write_tree(os.path.join(IMG, 'heap-tree-and-list.svg'), [dict(root=tree(pickups), caption='')],
           'A min-heap of seven pickup times drawn as a tree. 12:05 is at the top, position 0. Its children are '
           '12:15 at position 1 and 12:10 at position 2. 12:15 has children 12:40 and 12:20 at positions 3 and 4; '
           '12:10 has children 12:30 and 12:25 at positions 5 and 6. Every parent is earlier than its children.',
           heading='A heap: each parent is earlier than its children',
           note='As a list: 12:05 12:15 12:10 12:40 12:20 12:30 12:25. Children of [i] are at [2i+1] and [2i+2].',
           note_tone='muted')

# 12.2 push 12:08: sift up, computed
heap = list(pickups) + ['12:08']
i = len(heap) - 1
rows = [dict(label='append', cells=list(heap), hl={i: 'amber'},
             note=f'12:08 goes at the end, position {i}. Its parent is position {(i - 1) // 2}.', note_tone='muted')]
while i > 0 and heap[(i - 1) // 2] > heap[i]:
    p = (i - 1) // 2
    heap[p], heap[i] = heap[i], heap[p]
    rows.append(dict(label='swap', cells=list(heap), hl={p: 'amber', i: 'blue'},
                     note=f'{heap[i]} is later than 12:08: swap positions {p} and {i}.', note_tone='muted'))
    i = p
rows.append(dict(label='done', cells=list(heap), hl={i: 'green', (i - 1) // 2: 'grey'},
                 note=f'Its parent 12:05 is earlier: stop. {len(rows) - 1} swaps for 8 items.', note_tone='green'))
assert all(heap[(k - 1) // 2] <= heap[k] for k in range(1, len(heap)))
pushed = list(heap)
write_strip(os.path.join(IMG, 'heap-push-steps.svg'), rows,
            'Pushing 12:08 onto the heap. It is appended at position 7, swapped with its parent 12:40 at position 3, '
            'then with 12:15 at position 1, and stops below 12:05 at the root.',
            heading='Push: append, then sift up past later parents', cell=54)

# 12.2 pop: move the last item to the top, then sift down, computed
top = heap[0]
heap[0] = heap.pop()
i = 0
rows = [dict(label='move', cells=list(heap), hl={0: 'amber'},
             note=f'{top} is removed; the last item, {heap[0]}, moves to the top.', note_tone='muted')]
while True:
    kids = [c for c in (2 * i + 1, 2 * i + 2) if c < len(heap)]
    small = min(kids, key=lambda c: heap[c]) if kids else None
    if small is None or heap[small] >= heap[i]:
        break
    heap[i], heap[small] = heap[small], heap[i]
    rows.append(dict(label='swap', cells=list(heap), hl={small: 'amber', i: 'blue'},
                     note=f'The earlier child is {heap[i]}: swap positions {i} and {small}.', note_tone='muted'))
    i = small
rows.append(dict(label='done', cells=list(heap), hl={i: 'green'},
                 note=f'{heap[i]} has no earlier child: stop. pop() returned {top}.', note_tone='green'))
assert all(heap[(k - 1) // 2] <= heap[k] for k in range(1, len(heap)))
assert heap == ['12:08', '12:15', '12:10', '12:40', '12:20', '12:30', '12:25'], heap
write_strip(os.path.join(IMG, 'heap-pop-steps.svg'), rows,
            'Popping the heap. 12:05 is removed and the last item, 12:40, moves to the top. It swaps with its '
            'earlier child 12:08, then with 12:15, and stops at position 3 with no children.',
            heading='Pop: move the last item up top, then sift down', cell=54)
print('ok', pushed)
