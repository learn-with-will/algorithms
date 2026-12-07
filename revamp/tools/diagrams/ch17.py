"""Chapter 17 diagrams: Dijkstra's fastest-route tree on the delivery map, and a negative edge."""
import heapq
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

STREETS = [("cafe", "ana", 7), ("cafe", "ben", 2), ("ben", "ana", 3), ("ben", "cai", 8), ("ana", "cai", 2),
           ("ana", "dee", 6), ("cai", "dee", 1), ("cai", "eli", 5), ("dee", "eli", 3)]
POS = {'cafe': (60, 130), 'ana': (200, 40), 'ben': (170, 210), 'cai': (320, 130), 'dee': (450, 50),
       'eli': (470, 210)}
adj = {}
for a, b, m in STREETS:
    adj.setdefault(a, {})[b] = m
    adj.setdefault(b, {})[a] = m
dist, parent, done, heap = {'cafe': 0}, {'cafe': None}, set(), [(0, 'cafe')]
while heap:
    d, p = heapq.heappop(heap)
    if p in done:
        continue
    done.add(p)
    for n, w in adj[p].items():
        if n not in done and (n not in dist or d + w < dist[n]):
            dist[n], parent[n] = d + w, p
            heapq.heappush(heap, (d + w, n))
assert dist == {'cafe': 0, 'ana': 5, 'ben': 2, 'cai': 7, 'dee': 8, 'eli': 11}
tree = {frozenset((c, p)) for c, p in parent.items() if p}
graph.write(os.path.join(IMG, 'dijkstra-tree.svg'),
            {k: dict(x=x, y=y, tone='green' if k == 'cafe' else 'blue', sub=f'{dist[k]} min', sub_tone='blue')
             for k, (x, y) in POS.items()},
            [(a, b, m, 'blue' if frozenset((a, b)) in tree else 'faded') for a, b, m in STREETS],
            'Fastest times from the cafe: ben 2 minutes, ana 5 by way of ben, cai 7, dee 8 and eli 11. The '
            'highlighted streets show how each place is best reached: cafe to ben, ben to ana, ana to cai, cai to dee, '
            'dee to eli. The direct 7-minute street to ana is not used.',
            heading="Dijkstra from the cafe: fastest minutes to each place",
            notes=[('Blue streets: the fastest route to each place. Eli: 2 + 3 + 2 + 1 + 3 = 11.', 'muted')])

# 17.2 a directed graph with one negative edge
graph.write(os.path.join(IMG, 'negative-edge.svg'),
            {'cafe': dict(x=70, y=110, tone='green'), 'ana': dict(x=280, y=40, tone='amber'),
             'ben': dict(x=280, y=180, tone='blue'), 'cai': dict(x=480, y=40, tone='amber')},
            [('cafe', 'ana', 2), ('cafe', 'ben', 5), ('ben', 'ana', -4, 'red'), ('ana', 'cai', 3)],
            'A directed graph of leg costs. cafe to ana costs 2, cafe to ben 5, ana to cai 3, and the leg from ben to '
            'ana costs minus 4. The cheapest way to ana is through ben, 5 minus 4 is 1, not the direct 2.',
            heading='One negative leg: the cheapest way to ana goes through ben', directed=True,
            notes=[('cafe → ben → ana costs 5 − 4 = 1, less than the direct 2.', 'red')])
print('ok')
