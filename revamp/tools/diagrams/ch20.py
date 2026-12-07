"""Chapter 20 diagrams: repeated subproblems, the fewest-tokens table, and the catering knapsack table."""
import math
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402
import strip  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')
TOKENS = [1, 3, 4]

# 20.1 the top of fewest(6)'s call tree; repeated amounts in amber
asked = Counter()


def walk(n):
    asked[n] += 1
    for t in TOKENS:
        if t <= n:
            walk(n - t)


walk(6)
assert sum(asked.values()) == 24 and asked[2] == 4, asked
level1 = [6 - t for t in TOKENS]                       # 5, 3, 2
level2 = [(p, p - t) for p in level1 for t in TOKENS if t <= p]
xs1 = {5: 120, 3: 290, 2: 450}
nodes = {'r': dict(x=290, y=30, label='fewest(6)', tone='blue')}
edges = []
for a in level1:
    nodes[f'a{a}'] = dict(x=xs1[a], y=120, label=f'fewest({a})', tone='amber' if a == 2 else 'grey')
    edges.append(('r', f'a{a}', f'−{6 - a}'))
x = 40
for i, (p, c) in enumerate(level2):
    key = f'b{i}'
    nodes[key] = dict(x=x, y=220, label=f'f({c})', tone='amber' if c == 2 else 'grey')
    edges.append((f'a{p}', key, None))
    x += 80
graph.write(os.path.join(IMG, 'fewest-call-tree.svg'), nodes, edges,
            'The top two levels of the calls made by fewest(6) with tokens 1, 3 and 4. fewest(6) calls fewest(5), '
            'fewest(3) and fewest(2). Below them, fewest(5) calls f(4), f(2) and f(1); fewest(3) calls f(2) and f(0); '
            'fewest(2) calls f(1). The amount 2 already appears three times, shown in amber.',
            heading='fewest(6) asks the same questions again', directed=True,
            notes=[('In all, fewest(6) makes 24 calls, and works out fewest(2) 4 times.', 'muted')])

# 20.2 the table for amounts 0..12, and walking back from 6
best = [0] + [math.inf] * 12
last = [0] * 13
for a in range(1, 13):
    for t in TOKENS:
        if t <= a and best[a - t] + 1 < best[a]:
            best[a], last[a] = best[a - t] + 1, t
assert best[:13] == [0, 1, 2, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3] and last[6] == 3 and last[3] == 3
path = {6: 'green', 3: 'green', 0: 'green'}
strip.write(os.path.join(IMG, 'fewest-table.svg'),
            [dict(label='best', cells=[str(b) for b in best], hl=path,
                  ptr={6: ('6', 'green'), 3: ('3', 'green')}),
             dict(label='last', cells=['–'] + [str(t) for t in last[1:]], hl={6: 'green', 3: 'green'},
                  note='Walk back from 6: last[6] is 3, so go to 3; last[3] is 3, so go to 0. Tokens: 3 + 3.',
                  note_tone='green')],
            'The fewest-tokens table for amounts 0 to 12 with tokens 1, 3 and 4. best reads 0, 1, 2, 1, 1, 2, 2, 2, 2, '
            '3, 3, 3, 3. The last row holds the token used last for each amount. Walking back from 6: last of 6 is 3, '
            'go to 3; last of 3 is 3, go to 0. So 6 is paid as 3 and 3.',
            heading='Filling best[a] from 0 upwards', label_w=50)

# 20.3 the knapsack table, budget in steps of 10 euros
MENU = [("sandwich tray", 50, 60), ("fruit platter", 30, 35), ("cake", 40, 50),
        ("scones", 20, 22), ("cheese board", 60, 70)]
B = list(range(0, 101, 10))
table = [[0] * len(B)]
for _, cost, score in MENU:
    prev = table[-1]
    table.append([max(prev[j], prev[j - cost // 10] + score) if cost <= b else prev[j] for j, b in enumerate(B)])
assert table[-1][-1] == 120
rows = [dict(label='budget', cells=[str(b) for b in B], hl={j: 'blue' for j in range(len(B))}, index=False)]
short = ['sandwich', 'fruit', 'cake', 'scones', 'cheese']
for i, row in enumerate(table[1:]):
    hl = {len(B) - 1: 'green'} if i == len(MENU) - 1 else {}
    rows.append(dict(label=short[i], cells=[str(v) for v in row], hl=hl, index=False))
rows[-1]['note'] = 'Bottom right: 120 guests pleased within 100 euros (cake and cheese board).'
rows[-1]['note_tone'] = 'green'
strip.write(os.path.join(IMG, 'knapsack-table.svg'), rows,
            'The knapsack table for the catering menu. Columns are budgets from 0 to 100 euros in steps of 10. Each row '
            'adds one dish: sandwich tray, fruit platter, cake, scones, cheese board. Each cell is the most guests '
            'pleased using the dishes so far within that budget. The bottom right cell is 120: cake and cheese board.',
            heading='table[i][b]: best score from the first i dishes', label_w=74, cell=42)
print('ok')
