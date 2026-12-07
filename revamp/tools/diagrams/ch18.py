"""Chapter 18 diagrams: path compression, the branch network's minimum spanning tree, and a shortest-path tree."""
import heapq
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 18.1 path compression: a chain d -> c -> b -> a, then everything points at a
nodes = {'a': dict(x=90, y=40, tone='green', sub='root'), 'b': dict(x=90, y=110), 'c': dict(x=90, y=180),
         'd': dict(x=90, y=250, tone='amber', sub='find(d)'),
         'a2': dict(x=390, y=40, label='a', tone='green', sub='root'), 'b2': dict(x=270, y=150, label='b'),
         'c2': dict(x=390, y=150, label='c'), 'd2': dict(x=510, y=150, label='d', tone='amber')}
graph.write(os.path.join(IMG, 'path-compression.svg'), nodes,
            [('b', 'a', None), ('c', 'b', None), ('d', 'c', None),
             ('b2', 'a2', None, 'blue'), ('c2', 'a2', None, 'blue'), ('d2', 'a2', None, 'blue')],
            'Path compression. On the left, a chain: d points to c, c to b, b to the root a, so finding d\'s root takes '
            'three steps. On the right, after find(d), d, c and b all point straight at a.',
            heading='Path compression: after one find, everyone points at the root', directed=True,
            notes=[('Left: before find(d), 3 steps to the root. Right: after, 1 step for d, c and b.', 'muted')])

BR = {'harbour': (70, 60), 'market': (230, 40), 'park': (250, 170), 'station': (440, 180), 'campus': (480, 50)}
CABLES = [(4, "harbour", "market"), (6, "harbour", "park"), (9, "harbour", "campus"), (3, "market", "park"),
          (7, "market", "station"), (5, "park", "station"), (8, "park", "campus"), (2, "station", "campus")]

# 18.2 Kruskal, computed
parent = {b: b for b in BR}


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


mst, skipped = set(), []
for cost, a, b in sorted(CABLES):
    ra, rb = find(a), find(b)
    if ra == rb:
        skipped.append((a, b))
    else:
        parent[ra] = rb
        mst.add(frozenset((a, b)))
assert sum(c for c, a, b in CABLES if frozenset((a, b)) in mst) == 14 and skipped[0] == ('harbour', 'park')
graph.write(os.path.join(IMG, 'branch-mst.svg'),
            {k: dict(x=x, y=y, tone='green') for k, (x, y) in BR.items()},
            [(a, b, c, 'green' if frozenset((a, b)) in mst else ('red' if (a, b) == skipped[0] else 'faded'))
             for c, a, b in CABLES],
            'The five branches and the eight possible cables with their costs. The cheapest network uses station to '
            'campus 2, market to park 3, harbour to market 4 and park to station 5, total 14. The harbour to park cable '
            'at 6 is skipped because harbour and park are already linked.',
            heading='Kruskal: cheapest cables first, skipping loops (total 14)',
            notes=[('Green: chosen. Red: the first cable skipped, its ends were already linked. Costs in hundreds of euros.', 'muted')])

# 18.3 shortest-path tree from harbour, computed with Dijkstra
adj = {b: {} for b in BR}
for c, a, b in CABLES:
    adj[a][b] = adj[b][a] = c
dist, par, done, h = {'harbour': 0}, {}, set(), [(0, 'harbour')]
while h:
    d, p = heapq.heappop(h)
    if p in done:
        continue
    done.add(p)
    for n, w in adj[p].items():
        if n not in done and (n not in dist or d + w < dist[n]):
            dist[n], par[n] = d + w, p
            heapq.heappush(h, (d + w, n))
spt = {frozenset((c, p)) for c, p in par.items()}
assert dist['campus'] == 9 and par['station'] == 'market' and spt != mst
graph.write(os.path.join(IMG, 'branch-shortest-paths.svg'),
            {k: dict(x=x, y=y, tone='green' if k == 'harbour' else 'blue', sub=f'{dist[k]} from harbour',
                     sub_tone='blue') for k, (x, y) in BR.items()},
            [(a, b, c, 'blue' if frozenset((a, b)) in spt else 'faded') for c, a, b in CABLES],
            'Cheapest routes from harbour on the same network: market 4, park 6 by the direct cable, station 11 through '
            'market, campus 9 by the direct cable. These blue cables total 4 + 6 + 7 + 9 = 26, more than the spanning '
            'tree\'s 14, but each branch is closer to harbour.',
            heading='Shortest paths from harbour: a different tree (total 26)',
            notes=[('In the spanning tree, campus is 14 from harbour; here it is 9.', 'muted')])
print('ok', dist)
