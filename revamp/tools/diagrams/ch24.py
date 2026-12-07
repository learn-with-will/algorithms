"""Chapter 24 diagrams: two delivery rounds, the problem-solving loop, and the planner's city map."""
import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 24.1 best round vs nearest first, on a street grid
STOPS = {"ana": (2, 8), "ben": (1, 1), "cai": (5, 8), "dee": (7, 9), "eli": (5, 5), "fay": (4, 0), "gil": (2, 4)}
CAFE = (0, 0)


def blocks(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def length(order):
    pts = [CAFE] + [STOPS[s] for s in order] + [CAFE]
    return sum(blocks(p, q) for p, q in zip(pts, pts[1:]))


best = min((length(o), o) for o in permutations(STOPS))
here, left, nn = CAFE, set(STOPS), []
while left:
    nxt = min(left, key=lambda s: (blocks(here, STOPS[s]), s))
    nn.append(nxt)
    left.remove(nxt)
    here = STOPS[nxt]
assert best == (32, ('ben', 'gil', 'ana', 'cai', 'dee', 'eli', 'fay')) and length(nn) == 48, (best, nn)

nodes, edges = {}, []
for panel, (order, tone, title) in enumerate([(best[1], 'green', 'best: 32 blocks'),
                                               (tuple(nn), 'red', 'nearest first: 48')]):
    top = panel * 280
    pos = {'cafe': CAFE, **STOPS}
    for name, (x, y) in pos.items():
        nodes[f'{name}{panel}'] = dict(x=50 + x * 44, y=top + 10 + (9 - y) * 26, label=name,
                                       tone='blue' if name == 'cafe' else 'grey')
    nodes[f'title{panel}'] = dict(x=470, y=top + 120, label=title, tone=tone)
    path = ['cafe', *order, 'cafe']
    edges += [(f'{a}{panel}', f'{b}{panel}', None, tone) for a, b in zip(path, path[1:])]
graph.write(os.path.join(IMG, 'delivery-rounds.svg'), nodes, edges,
            'Two delivery rounds on a street grid, starting and ending at the café in the bottom left corner. Top: the '
            'best round, ben, gil, ana, cai, dee, eli, fay, 32 blocks, which goes up the left side and down the right. '
            'Bottom: always riding to the nearest stop gives ben, fay, eli, cai, ana, gil, dee, 48 blocks, which '
            'zig-zags across the map and ends far from the café.',
            heading='One round, two plans: exact search vs nearest first', directed=True,
            notes=[('Lines show the order of stops; the bike rides along the streets, east-west then north-south.',
                    'muted')])

# 24.2 the problem-solving loop
steps = ['restate', 'small examples', 'brute force', 'find the slow part', 'pick a tool', 'test vs brute force']
nodes = {}
for i, s in enumerate(steps):
    col, row = i % 3, i // 3
    x = 100 + col * 180 if row == 0 else 460 - col * 180
    nodes[s] = dict(x=x, y=40 + row * 110, tone='green' if s == 'brute force' else 'grey')
edges = [(a, b, None) for a, b in zip(steps, steps[1:])]
graph.write(os.path.join(IMG, 'problem-solving-loop.svg'), nodes, edges,
            'Six steps for a new problem. Top row: restate, small examples, brute force. Bottom row, right '
            'to left: find the slow part, pick a tool, test against the brute force.',
            heading='A method for a problem you have never seen', directed=True,
            notes=[('The brute force is your safety net: every faster version is tested against it.', 'muted')])

# 24.3 the planner's city, with the best round for the bag's four stops
POS = {'cafe': (60, 150), 'ana': (170, 50), 'ben': (170, 160), 'gil': (110, 260), 'cai': (310, 40),
       'dee': (330, 160), 'eli': (480, 60), 'fay': (430, 250)}
STREETS = [("cafe", "ana", 8), ("cafe", "ben", 6), ("cafe", "gil", 5), ("ana", "ben", 3),
           ("ana", "cai", 7), ("ben", "dee", 8), ("cai", "dee", 7), ("cai", "eli", 8),
           ("dee", "fay", 6), ("eli", "fay", 7), ("fay", "gil", 3), ("gil", "ben", 9)]
USED = {frozenset(p) for p in [('cafe', 'ben'), ('ben', 'ana'), ('ana', 'cai'), ('cai', 'dee'),
                               ('dee', 'fay'), ('fay', 'gil'), ('gil', 'cafe')]}
assert sum(w for a, b, w in STREETS if frozenset((a, b)) in USED) == 37
CHOSEN = {'ben', 'cai', 'dee', 'fay'}
nodes = {p: dict(x=x, y=y, tone='blue' if p == 'cafe' else 'green' if p in CHOSEN else 'grey')
         for p, (x, y) in POS.items()}
edges = [(a, b, w, 'green' if frozenset((a, b)) in USED else 'grey') for a, b, w in STREETS]
graph.write(os.path.join(IMG, 'planner-city.svg'), nodes, edges,
            'The planner\'s city: the café and seven customers joined by twelve streets, with minutes on each. The bag '
            'holds parcels for ben, cai, dee and fay, shown green. The best round, in green streets, goes café to ben '
            '6, ben to ana 3, ana to cai 7, cai to dee 7, dee to fay 6, fay to gil 3 and gil back to the café 5: '
            '37 minutes, passing ana and gil without stopping.',
            heading='The best round for today\'s bag: 37 minutes',
            notes=[('Green places get a parcel; the round passes ana and gil on the fastest streets.', 'muted')])
print('ok')
