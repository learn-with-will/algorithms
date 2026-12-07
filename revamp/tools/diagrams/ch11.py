"""Chapter 11 diagrams: the decision tree for sorting three items, and LSD radix sort's passes."""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402
from strip import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 11.1 a decision tree for three items a, b, c (insertion sort's questions)
q = dict(tone='blue')
nodes = {
    'r': dict(x=280, y=25, label='a < b?', **q),
    'l': dict(x=160, y=95, label='b < c?', **q),
    'R': dict(x=400, y=95, label='a < c?', **q),
    'abc': dict(x=70, y=165, label='a b c', tone='green'),
    'l2': dict(x=230, y=165, label='a < c?', **q),
    'bac': dict(x=330, y=165, label='b a c', tone='green'),
    'R2': dict(x=470, y=165, label='b < c?', **q),
    'acb': dict(x=170, y=235, label='a c b', tone='green'),
    'cab': dict(x=280, y=235, label='c a b', tone='green'),
    'bca': dict(x=410, y=235, label='b c a', tone='green'),
    'cba': dict(x=520, y=235, label='c b a', tone='green'),
}
edges = [('r', 'l', 'yes'), ('r', 'R', 'no'), ('l', 'abc', 'yes'), ('l', 'l2', 'no'), ('l2', 'acb', 'yes'),
         ('l2', 'cab', 'no'), ('R', 'bac', 'yes'), ('R', 'R2', 'no'), ('R2', 'bca', 'yes'), ('R2', 'cba', 'no')]
leaves = [n['label'] for n in nodes.values() if n['tone'] == 'green']
assert sorted(leaves) == sorted(' '.join(p) for p in itertools.permutations('abc'))


def answer(vals):  # follow the tree for real values and check the leaf is right
    a, b, c = vals
    key = 'r'
    while nodes[key]['tone'] == 'blue':
        x, _, y = nodes[key]['label'].rstrip('?').split()
        yes = dict(a=a, b=b, c=c)[x] < dict(a=a, b=b, c=c)[y]
        key = next(e[1] for e in edges if e[0] == key and e[2] == ('yes' if yes else 'no'))
    order = nodes[key]['label'].split()
    return [dict(a=a, b=b, c=c)[v] for v in order]


for p in itertools.permutations([1, 2, 3]):
    assert answer(p) == [1, 2, 3], p
graph.write(os.path.join(IMG, 'sort-decision-tree.svg'), nodes, edges,
            'A decision tree for sorting three items a, b and c. The root asks whether a is less than b, and each '
            'answer leads to another question until a leaf names one of the six orders. Two leaves are reached '
            'after two questions and four after three, so the worst case is three comparisons.',
            heading='Sorting a, b, c: every path ends at one of 6 orders', directed=True,
            notes=[('6 orders need 6 leaves; a tree with only 2 levels of questions has at most 4.', 'muted')])

# 11.2 LSD radix sort on three-digit receipts, computed
receipts = [329, 457, 657, 839, 436, 720, 355]
rows = [dict(label='start', cells=[str(x) for x in receipts], index=False, hl={},
             note='Seven receipts, three digits each: three passes.', note_tone='muted')]
nums = receipts
for place, name, short in ((1, 'ones', '1s'), (10, 'tens', '10s'), (100, 'hundreds', '100s')):
    buckets: list[list[int]] = [[] for _ in range(10)]
    for x in nums:
        buckets[x // place % 10].append(x)
    nums = [x for b in buckets for x in b]
    rows.append(dict(label=f'by {short}', cells=[str(x) for x in nums], index=False,
                     hl={i: 'green' if place == 100 else 'blue' for i in range(len(nums))},
                     note=f'Grouped by the {name} digit; ties keep the order of the row above.',
                     note_tone='green' if place == 100 else 'muted'))
assert nums == sorted(receipts)
write(os.path.join(IMG, 'radix-sort-passes.svg'), rows,
      'Seven three-digit receipts radix sorted. The first pass groups them by the ones digit, the second by the '
      'tens digit and the third by the hundreds digit. Each pass keeps the order of the one before for equal '
      'digits, and after the third pass they read 329, 355, 436, 457, 657, 720, 839.',
      heading='LSD radix sort: one stable pass per digit, right to left')
print('ok')
