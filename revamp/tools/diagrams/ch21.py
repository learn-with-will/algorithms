"""Chapter 21 diagrams: the LCS grid, the edit-distance grid, and rising sales days."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import strip  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')


def grid_rows(a, b, d, path, keep, head_tone='blue'):
    rows = [dict(label='', cells=['', '–'] + list(b), hl={j: head_tone for j in range(2, len(b) + 2)}, index=False)]
    for i in range(len(a) + 1):
        hl = {}
        for j in range(len(b) + 1):
            if (i, j) in path:
                hl[j + 1] = 'green' if (i, j) in keep else 'amber'
        hl[0] = head_tone if i else 'grey'
        rows.append(dict(label='', cells=[a[i - 1] if i else '–'] + [str(v) for v in d[i]], hl=hl, index=False))
    return rows


# 21.1 LCS of Ana's and Ben's weeks
A, B = 'LTCLSMT', 'TLCSLM'
t = [[0] * (len(B) + 1) for _ in range(len(A) + 1)]
for i in range(1, len(A) + 1):
    for j in range(1, len(B) + 1):
        t[i][j] = t[i - 1][j - 1] + 1 if A[i - 1] == B[j - 1] else max(t[i - 1][j], t[i][j - 1])
i, j, path, keep, out = len(A), len(B), set(), set(), []
while i > 0 and j > 0:
    path.add((i, j))
    if A[i - 1] == B[j - 1]:
        keep.add((i, j))
        out.append(A[i - 1])
        i, j = i - 1, j - 1
    elif t[i - 1][j] >= t[i][j - 1]:
        i -= 1
    else:
        j -= 1
assert ''.join(reversed(out)) == 'LCLM', out
rows = grid_rows(A, B, t, path, keep)
rows[-1]['note'] = 'Green: matching orders on the walk back, L C L M. Amber: steps that drop an order.'
rows[-1]['note_tone'] = 'ink'
strip.write(os.path.join(IMG, 'lcs-grid.svg'), rows,
            'The longest common subsequence grid. Rows are Ana\'s week, L T C L S M T; columns are Ben\'s week, '
            'T L C S L M. Each cell is the longest shared subsequence of the two prefixes; the bottom right is 4. '
            'Walking back from the corner, green cells mark the matches L, C, L and M; amber cells are steps that drop '
            'an order from one side.',
            heading='LCS grid: Ana\'s week down, Ben\'s week across', label_w=10, cell=40)

# 21.2 edit distance mocha -> matcha
A, B = 'mocha', 'matcha'
d = [[0] * (len(B) + 1) for _ in range(len(A) + 1)]
for i in range(len(A) + 1):
    d[i][0] = i
for j in range(len(B) + 1):
    d[0][j] = j
for i in range(1, len(A) + 1):
    for j in range(1, len(B) + 1):
        d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (A[i - 1] != B[j - 1]))
assert d[-1][-1] == 2
i, j, path, keep = len(A), len(B), {(0, 0)}, set()
while i or j:
    path.add((i, j))
    if i and j and d[i][j] == d[i - 1][j - 1] + (A[i - 1] != B[j - 1]):
        if A[i - 1] == B[j - 1]:
            keep.add((i, j))
        i, j = i - 1, j - 1
    elif j and d[i][j] == d[i][j - 1] + 1:
        j -= 1
    else:
        i -= 1
keep.add((0, 0))
rows = grid_rows(A, B, d, path, keep)
rows[-1]['note'] = 'Green: letters kept. Amber: one edit each, insert a, then o becomes t. Distance 2.'
rows[-1]['note_tone'] = 'ink'
strip.write(os.path.join(IMG, 'edit-distance-grid.svg'), rows,
            'The edit distance grid from mocha, down the side, to matcha, across the top. The first row and column '
            'count 0 to 6 and 0 to 5. The bottom right cell is 2. The cheapest path keeps m, inserts a, replaces o with t, '
            'and keeps c, h and a.',
            heading='Edit distance: mocha down, matcha across', label_w=10, cell=44)

# 21.3 rising sales
SALES = [12, 9, 15, 11, 14, 10, 18, 16, 20, 13]
length = [1] * len(SALES)
for i in range(len(SALES)):
    for j in range(i):
        if SALES[j] < SALES[i]:
            length[i] = max(length[i], length[j] + 1)
assert max(length) == 5
run = {1: 'green', 3: 'green', 4: 'green', 7: 'green', 8: 'green'}
assert [SALES[k] for k in sorted(run)] == [9, 11, 14, 16, 20]
strip.write(os.path.join(IMG, 'rising-sales.svg'),
            [dict(label='sales', cells=[str(s) for s in SALES], hl=run,
                  note='One longest rising run: 9, 11, 14, 16, 20 (days 1, 3, 4, 7, 8).', note_tone='green'),
             dict(label='length', cells=[str(n) for n in length], hl={8: 'green'},
                  note='length[i]: the longest rising run that ends on day i.', note_tone='muted')],
            'Ten days of cake sales: 12, 9, 15, 11, 14, 10, 18, 16, 20, 13. One longest rising run, skipping days, is '
            '9, 11, 14, 16, 20, on days 1, 3, 4, 7 and 8. The row below gives, for each day, the longest rising run '
            'ending there: 1, 1, 2, 2, 3, 2, 4, 4, 5, 3.',
            heading='Rising sales, days may be skipped', label_w=56)
print('ok', length)
