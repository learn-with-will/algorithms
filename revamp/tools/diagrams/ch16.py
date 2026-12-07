"""Chapter 16 diagrams: the delivery map, BFS levels, a DFS walk, and the catering prep steps."""
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

STREETS = [("cafe", "ana", 7), ("cafe", "ben", 2), ("ben", "ana", 3), ("ben", "cai", 8), ("ana", "cai", 2),
           ("ana", "dee", 6), ("cai", "dee", 1), ("cai", "eli", 5), ("dee", "eli", 3), ("gus", "hal", 4)]
POS = {'cafe': (60, 130), 'ana': (200, 40), 'ben': (170, 210), 'cai': (320, 130), 'dee': (450, 50),
       'eli': (470, 210), 'gus': (330, 280), 'hal': (470, 280)}
adj = {}
for a, b, m in STREETS:
    adj.setdefault(a, {})[b] = m
    adj.setdefault(b, {})[a] = m


def nodes(tones=None, subs=None):
    tones, subs = tones or {}, subs or {}
    return {k: dict(x=x, y=y, tone=tones.get(k, 'grey'), sub=subs.get(k), sub_tone='blue') for k, (x, y) in POS.items()}


# 16.1 the map with minutes
graph.write(os.path.join(IMG, 'delivery-map.svg'), nodes({'cafe': 'green'}),
            [(a, b, m) for a, b, m in STREETS],
            'The delivery map as a graph. The cafe connects to ana in 7 minutes and to ben in 2. ben connects to ana in '
            '3 and to cai in 8; ana to cai in 2 and to dee in 6; cai to dee in 1 and to eli in 5; dee to eli in 3. '
            'Separately, gus and hal are joined by a 4-minute street across the river.',
            heading='The delivery map: places and streets, with minutes',
            notes=[('gus and hal are across the river: no street links them to the others.', 'muted')])

# 16.2 BFS levels from the cafe, computed
parent, level, q = {'cafe': None}, {'cafe': 0}, deque(['cafe'])
while q:
    p = q.popleft()
    for n in adj[p]:
        if n not in parent:
            parent[n], level[n] = p, level[p] + 1
            q.append(n)
assert level == {'cafe': 0, 'ana': 1, 'ben': 1, 'cai': 2, 'dee': 2, 'eli': 3}
tone_by_level = {0: 'green', 1: 'blue', 2: 'amber', 3: 'red'}
tree = {frozenset((c, p)) for c, p in parent.items() if p}
graph.write(os.path.join(IMG, 'bfs-levels.svg'),
            nodes({k: tone_by_level[v] for k, v in level.items()},
                  {k: f'{v} street' + ('s' if v != 1 else '') for k, v in level.items()}),
            [(a, b, None, 'blue' if frozenset((a, b)) in tree else 'faded') for a, b, _ in STREETS if a in level],
            'Breadth-first search from the cafe. ana and ben are one street away, cai and dee two, eli three. '
            'The highlighted streets are the ones the search first used to reach each place: cafe to ana, cafe to '
            'ben, ana to cai, ana to dee, and cai to eli. gus and hal are never reached.',
            heading='BFS from the cafe: level by level',
            notes=[('Blue streets: how each place was first reached. gus and hal: never reached.', 'muted')])

# 16.3 DFS order from the cafe, computed
order, seen, via = [], set(), {}


def dfs(p):
    seen.add(p)
    order.append(p)
    for n in adj[p]:
        if n not in seen:
            via[n] = p
            dfs(n)


dfs('cafe')
assert order == ['cafe', 'ana', 'ben', 'cai', 'dee', 'eli']
dtree = {frozenset((c, p)) for c, p in via.items()}
graph.write(os.path.join(IMG, 'dfs-order.svg'),
            nodes({k: 'green' if k == 'cafe' else 'blue' for k in order}, {k: f'#{i + 1}' for i, k in enumerate(order)}),
            [(a, b, None, 'blue' if frozenset((a, b)) in dtree else 'faded') for a, b, _ in STREETS if a in seen],
            'Depth-first search from the cafe goes cafe, ana, ben, cai, dee, eli: each step follows the first street to '
            'a place not yet seen, and only backs up at a dead end. The highlighted streets form one long path from '
            'the cafe through ana, ben, cai and dee to eli.',
            heading='DFS from the cafe: as deep as possible first',
            notes=[('The numbers give the order places are first reached.', 'muted')])

# 16.4 catering prep steps as a directed graph
steps = {"grind beans": [], "brew coffee": ["grind beans"], "bake scones": [], "slice scones": ["bake scones"],
         "whip cream": [], "fill scones": ["slice scones", "whip cream"], "pack order": ["brew coffee", "fill scones"]}
pos = {'grind beans': (80, 40), 'brew coffee': (270, 40), 'bake scones': (80, 130), 'slice scones': (270, 130),
       'whip cream': (270, 210), 'fill scones': (420, 170), 'pack order': (470, 60)}
graph.write(os.path.join(IMG, 'catering-steps.svg'),
            {k: dict(x=x, y=y, tone='green' if not steps[k] else 'blue') for k, (x, y) in pos.items()},
            [(b, a, None) for a, before in steps.items() for b in before],
            'The catering prep steps as arrows. grind beans comes before brew coffee; bake scones before slice scones; '
            'slice scones and whip cream before fill scones; brew coffee and fill scones before pack order.',
            heading='Prep steps: an arrow means "do this first"', directed=True,
            notes=[('Green steps wait for nothing and can start straight away.', 'muted')])
print('ok')
