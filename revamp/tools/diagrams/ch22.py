"""Chapter 22 diagrams: the take-or-skip tree for three extras, and an eight-queens board."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bintree  # noqa: E402
import strip  # noqa: E402
from bintree import N  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 22.1 take (left) or skip (right): extra shot 80, syrup 60, cream 70, budget 200
PRICES = [80, 60, 70]
BUDGET = 200


def build(i, total):
    if i == len(PRICES):
        return N(total, tone='green')
    take = total + PRICES[i]
    left = build(i + 1, take) if take <= BUDGET else N(take, tone='red', sub='over')
    return N(total, left, build(i + 1, total))


root = build(0, 0)
bintree.write(os.path.join(IMG, 'extras-tree.svg'), [dict(root=root)],
              'The take-or-skip tree for an extra shot at 80 cents, syrup at 60 and cream at 70, with a budget of 200. '
              'Each level decides one extra: left takes it, right skips it, and each node shows the total so far. '
              'Taking all three would cost 210, over budget, so that branch stops early, shown in red. The other seven '
              'leaves, in green, are the sets that fit: 140, 150, 80, 130, 60, 70 and 0 cents.',
              heading='Take (left) or skip (right): totals in cents', sub_below=True,
              note='Levels: extra shot 80, then syrup 60, then cream 70. Budget 200.', note_tone='muted')

# 22.2 the first eight-queens solution found by backtracking
COLS = [0, 4, 7, 5, 2, 6, 1, 3]
rows = []
for r, c in enumerate(COLS):
    cells = ['Q' if j == c else '' for j in range(8)]
    hl = {j: ('black' if j == c else ('grey' if (r + j) % 2 else 'faded')) for j in range(8)}
    rows.append(dict(label=f'row {r}', cells=cells, hl=hl, index=r == 7))
strip.write(os.path.join(IMG, 'eight-queens.svg'), rows,
            'An eight by eight board with eight queens, one per row, none attacking another. Row 0 has its queen in '
            'column 0, then row 1 in column 4, row 2 in column 7, row 3 in column 5, row 4 in column 2, row 5 in '
            'column 6, row 6 in column 1 and row 7 in column 3.',
            heading='The first of 92 answers: queens at 0, 4, 7, 5, 2, 6, 1, 3', label_w=50, cell=40)
print('ok')
