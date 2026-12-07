"""Draws graph diagrams (the delivery map, prep steps, branch networks) as SVG white cards.

Used by revamp/tools/diagrams/<name>.py scripts, which write SVGs into content/images/.

    nodes = {
        'Café': dict(x=60, y=110, tone='blue', sub='0'),   # sub = small text under the node
        'A': dict(x=200, y=50),
        'A2': dict(x=200, y=150, label='A'),            # label = text shown (keys must be unique)
    }
    edges = [
        ('Café', 'A', 4),                 # weight shown at the middle (None = no label)
        ('A', 'B', 2, 'green'),           # tone: green, red, blue, amber, grey, faded
    ]
    write(path, nodes, edges, alt, heading=None, directed=False, notes=[('text', 'ink')])
"""
from html import escape
import math

from strip import TONES, INK, FONT, MONO

EDGE = {'grey': '#a8a29e', 'faded': '#e7e5e4', 'green': '#16a34a', 'red': '#e11d48',
        'blue': '#2563eb', 'amber': '#d97706'}


def _box(label):
    w = max(40, 14 + 9 * len(label))
    return w, 34


def svg(nodes, edges, alt, heading=None, directed=False, notes=(), width=560, height=None):
    top = 50 if heading else 16
    max_y = max(n['y'] for n in nodes.values())
    body_h = max_y + 40 + (16 if any(n.get('sub') is not None for n in nodes.values() if n['y'] == max_y) else 0)
    notes_h = 22 * len(notes)
    height = height or top + body_h + notes_h + 14
    parts = []
    if heading:
        parts.append(f'<text x="24" y="34" font-weight="700" fill="#1f2937">{escape(heading)}</text>')
    parts.append('<defs>' + ''.join(
        f'<marker id="arrow-{t}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
        for t, c in EDGE.items()) + '</defs>')

    def pos(name):
        n = nodes[name]
        return n['x'], n['y'] + top

    labels = []
    for e in edges:
        a, b, w = e[0], e[1], e[2]
        tone = e[3] if len(e) > 3 and e[3] else 'grey'
        (x1, y1), (x2, y2) = pos(a), pos(b)
        # shorten the line so it stops at the node box edges
        bw, bh = _box(nodes[b].get('label', b))
        aw, ah = _box(nodes[a].get('label', a))
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy) or 1

        def cut(wd, ht):
            # distance from centre to box edge along the line direction
            tx = (wd / 2) / abs(dx / dist) if dx else float('inf')
            ty = (ht / 2) / abs(dy / dist) if dy else float('inf')
            return min(tx, ty) + 3

        ca, cb = cut(aw, ah), cut(bw, bh)
        sx, sy = x1 + dx / dist * ca, y1 + dy / dist * ca
        ex, ey = x2 - dx / dist * cb, y2 - dy / dist * cb
        sw = 3 if tone in ('green', 'red', 'blue', 'amber') else 1.6
        dash = ' stroke-dasharray="5 4"' if tone == 'faded' else ''
        marker = f' marker-end="url(#arrow-{tone})"' if directed else ''
        parts.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{EDGE[tone]}" '
                     f'stroke-width="{sw}"{dash}{marker}/>')
        if w is not None:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            txt = str(w)
            tw = 10 + 8 * len(txt)
            col = INK.get(tone, '#57534e') if tone not in ('grey', 'faded') else '#57534e'
            labels.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - 10:.1f}" width="{tw}" height="20" rx="5" '
                          f'fill="#ffffff" stroke="#e7e5e4"/>'
                          f'<text x="{mx:.1f}" y="{my + 5:.1f}" text-anchor="middle" font-size="13" '
                          f'font-weight="700" fill="{col}" font-family="{MONO}">{escape(txt)}</text>')
    parts.extend(labels)
    for name, n in nodes.items():
        x, y = pos(name)
        fill, stroke, color = TONES[n.get('tone', 'grey')]
        shown = n.get('label', name)
        w, h = _box(shown)
        sw = 2 if n.get('tone') in ('green', 'red', 'blue', 'amber') else 1
        parts.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w}" height="{h}" rx="17" '
                     f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        parts.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="14" font-weight="700" '
                     f'fill="{color}">{escape(shown)}</text>')
        if n.get('sub') is not None:
            parts.append(f'<text x="{x:.1f}" y="{y + h / 2 + 15:.1f}" text-anchor="middle" font-size="12" '
                         f'font-weight="700" fill="{INK[n.get("sub_tone", "muted")]}" font-family="{MONO}">'
                         f'{escape(str(n["sub"]))}</text>')
    y = top + body_h
    for text, tone in notes:
        parts.append(f'<text x="24" y="{y + 14}" font-size="13" fill="{INK[tone]}">{escape(text)}</text>')
        y += 22
    body = '\n  '.join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'font-family="{FONT}" font-size="14">\n'
        f'  <title>{escape(alt)}</title>\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="#ffffff" stroke="#d6d3d1"/>\n'
        f'  {body}\n</svg>\n'
    )


def write(path, nodes, edges, alt, **kw):
    if '[' in alt or ']' in alt:
        raise ValueError('alt text must not contain [ or ]')
    open(path, 'w', encoding='utf-8', newline='\n').write(svg(nodes, edges, alt, **kw))
    return alt
