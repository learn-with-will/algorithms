"""Chapter 19 diagrams: filling the bean bag, back-room bookings, two greedy traps, a Huffman tree, coins 1, 3, 4."""
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bintree  # noqa: E402
import strip  # noqa: E402
from bintree import N  # noqa: E402
from strip import TONES, INK, FONT  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')


def timeline(panels, alt, heading, width=560, label_w=96, first=9, last=19):
    """panels: list of dict(title, bars=[(label, start, end, tone)], note, note_tone)."""
    if '[' in alt or ']' in alt:
        raise ValueError('alt text must not contain [ or ]')
    x0, x1 = label_w + 14, width - 20
    hw = (x1 - x0) / (last - first)
    parts, y = [], 20
    parts.append(f'<text x="24" y="{y + 14}" font-weight="700" fill="#1f2937">{escape(heading)}</text>')
    y += 36
    for p in panels:
        if p.get('title'):
            parts.append(f'<text x="24" y="{y + 4}" font-size="13" font-weight="700" fill="#78716c">{escape(p["title"])}</text>')
            y += 14
        for h in range(first, last + 1):
            x = x0 + (h - first) * hw
            parts.append(f'<text x="{x}" y="{y + 8}" text-anchor="middle" font-size="10" fill="#a8a29e">{h}</text>')
        y += 14
        top = y
        for label, start, end, tone in p['bars']:
            fill, stroke, color = TONES[tone]
            xa, xb = x0 + (start - first) * hw, x0 + (end - first) * hw
            parts.append(f'<text x="24" y="{y + 17}" font-size="12" font-weight="700" fill="{color if tone != "faded" else "#a8a29e"}">{escape(label)}</text>')
            dash = ' stroke-dasharray="4 3"' if tone == 'faded' else ''
            sw = 1 if tone in ('grey', 'faded') else 2
            parts.append(f'<rect x="{xa + 1}" y="{y + 3}" width="{xb - xa - 2}" height="20" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}/>')
            y += 26
        for h in range(first, last + 1):
            x = x0 + (h - first) * hw
            parts.insert(0, f'<line x1="{x}" y1="{top}" x2="{x}" y2="{y}" stroke="#f5f5f4"/>')
        if p.get('note'):
            parts.append(f'<text x="24" y="{y + 16}" font-size="13" fill="{INK[p.get("note_tone", "ink")]}">{escape(p["note"])}</text>')
            y += 22
        y += 16
    height = y
    body = '\n  '.join(parts)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="{FONT}" font-size="14">\n'
           f'  <title>{escape(alt)}</title>\n'
           f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="#ffffff" stroke="#d6d3d1"/>\n'
           f'  {body}\n</svg>\n')
    return svg


def write(name, svg):
    open(os.path.join(IMG, name), 'w', encoding='utf-8', newline='\n').write(svg)


# 19.1 the bean bag: 1,000 g in 100 g cells, best value per gram first
cells = ['K'] * 3 + ['E'] * 4 + ['C'] * 3
hl = {i: 'green' for i in range(3)} | {i: 'blue' for i in range(3, 7)} | {i: 'amber' for i in range(7, 10)}
strip.write(os.path.join(IMG, 'bean-bag.svg'),
            [dict(label='bag', cells=cells, hl=hl, index=False,
                  note='K kenya 300 g (all), E ethiopia 400 g (all), C colombia 300 g of 600 g', note_tone='ink'),
             dict(label='value', cells=['21'] + [''] * 2 + ['20'] + [''] * 3 + ['9'] + [''] * 2, hl=hl, index=False,
                  note='21 + 20 + 9 = 50 euros, the most this bag can hold', note_tone='green')],
            'The bean bag holds 1,000 grams, drawn as ten 100 gram cells. Best value per gram first: all 300 grams of '
            'kenya worth 21 euros, all 400 grams of ethiopia worth 20 euros, then 300 of colombia\'s 600 grams worth 9 '
            'euros. Total 50 euros.',
            heading='Filling the bag: best value per gram first', label_w=60)

# 19.2 back-room bookings, sorted by end time; greedy picks are green
REQUESTS = [("yoga", 9, 11), ("book club", 10, 12), ("chess", 11, 13), ("knitting", 12, 16),
            ("tutoring", 13, 14), ("choir", 14, 16), ("poetry", 15, 17), ("film", 16, 18),
            ("baby group", 9, 10), ("quiz", 17, 19), ("art class", 10, 15)]
chosen, free = [], 0
for name, s, e in sorted(REQUESTS, key=lambda r: r[2]):
    if s >= free:
        chosen.append(name)
        free = e
assert chosen == ['baby group', 'book club', 'tutoring', 'choir', 'film'], chosen
bars = [(n, s, e, 'green' if n in chosen else 'faded') for n, s, e in sorted(REQUESTS, key=lambda r: r[2])]
write('back-room-bookings.svg', timeline(
    [dict(bars=bars, note='Earliest end first: 5 events, the most that fit', note_tone='green')],
    'Eleven booking requests for the back room, sorted by end time, on an axis from 9 to 19 hours. Taking each event '
    'that starts after the last chosen one ends picks baby group 9 to 10, book club 10 to 12, tutoring 13 to 14, '
    'choir 14 to 16 and film 16 to 18: five events. The other six overlap a chosen one.',
    'Booking the back room: earliest end first'))

# 19.2 two traps: shortest first, earliest start first
write('greedy-order-traps.svg', timeline(
    [dict(title='Shortest first', bars=[('A', 9, 13, 'green'), ('B', 12, 14, 'red'), ('C', 13, 17, 'green')],
          note='Shortest first takes B, which blocks A and C: 1 event. Earliest end: A and C.', note_tone='red'),
     dict(title='Earliest start first', bars=[('long', 9, 18, 'red'), ('a', 10, 11, 'green'), ('b', 12, 13, 'green')],
          note='Earliest start takes long, which blocks a and b: 1 event. Earliest end: a and b.', note_tone='red')],
    'Two counterexamples. Top: A from 9 to 13, B from 12 to 14, C from 13 to 17. Shortest first takes B, which '
    'overlaps both others, so 1 event; earliest end first takes A and C. Bottom: long from 9 to 18, a from 10 to 11, '
    'b from 12 to 13. Earliest start first takes long, so 1 event; earliest end first takes a and b.',
    'Two orders that look sensible and fail', first=9, last=18))

# 19.3 Huffman tree for the order log LLTLCLTSLLMTLCLTLLTC
tree = N('20', N('L', sub='0', tone='green'),
         N('10', N('T', sub='10', tone='green'),
           N('5', N('2', N('S', sub='1100', tone='green'), N('M', sub='1101', tone='green')),
             N('C', sub='111', tone='green'))))
bintree.write(os.path.join(IMG, 'huffman-tree.svg'), [dict(root=tree)],
              'The Huffman tree for the order log. The root counts 20 letters. Its left child is the leaf L, seen 10 '
              'times, code 0. Its right child counts 10: left is T, 5 times, code 10; right counts 5, with C, 3 times, '
              'code 111, on the right and a node counting 2 on the left whose leaves are S, code 1100, and M, code 1101.',
              heading='Huffman tree: left adds 0, right adds 1', sub_below=True,
              note='Counts: L 10, T 5, C 3, S 1, M 1. Rare letters sit deepest.', note_tone='muted')

# 19.4 coins 1, 3, 4 paying 6
strip.write(os.path.join(IMG, 'coins-1-3-4.svg'),
            [dict(label='greedy', cells=['4', '1', '1'], hl={0: 'red', 1: 'red', 2: 'red'}, index=False,
                  note='largest token first: 3 tokens', note_tone='red'),
             dict(label='fewest', cells=['3', '3'], hl={0: 'green', 1: 'green'}, index=False,
                  note='two 3s: 2 tokens', note_tone='green')],
            'Paying 6 points with tokens worth 1, 3 and 4. Greedy takes the largest token first: 4, then 1 and 1, three tokens. '
            'The fewest is two tokens: 3 and 3.',
            heading='Paying 6 with tokens 1, 3 and 4', cell=48)
print('ok')
