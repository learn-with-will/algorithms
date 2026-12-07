"""Draws binary trees (heaps, search trees, rotations, Huffman trees) as SVG white cards.

The shell's `tree` block can't show left vs right children, so search trees are drawn here.

    from bintree import N, write
    root = N('M', N('C', N('A'), None), N('T', tone='green'))   # N(label, left, right, tone=, sub=, edge=)
    write(path, [dict(root=root, caption='before')], alt, heading=None)

Several trees in the list are drawn side by side (before / after). Each node is placed by its
position in an inorder walk, so a missing left or right child still shows on the correct side.
`sub` is small text beside a node (a balance factor, a list index), or under it with sub_below=True; `edge` colours the line to
the node's parent.
"""
from html import escape

from strip import TONES, INK, FONT, MONO

EDGE = {'grey': '#a8a29e', 'faded': '#e7e5e4', 'green': '#16a34a', 'red': '#e11d48',
        'blue': '#2563eb', 'amber': '#d97706'}


def N(label, left=None, right=None, tone='grey', sub=None, edge=None, label_tone=None):
    return dict(label=str(label), left=left, right=right, tone=tone, sub=sub, edge=edge)


def _layout(node, depth, order, out):
    if node is None:
        return
    _layout(node['left'], depth + 1, order, out)
    out.append((node, depth, len(out)))
    _layout(node['right'], depth + 1, order, out)


def svg(trees, alt, heading=None, width=560, level_h=62, note=None, note_tone='ink', sub_below=False):
    top = 52 if heading else 20
    panels = []
    max_depth = 0
    for t in trees:
        out = []
        _layout(t['root'], 0, None, out)
        panels.append(out)
        max_depth = max([max_depth] + [d for _, d, _ in out])
    has_caption = any(t.get('caption') for t in trees)
    body_h = (max_depth + 1) * level_h + (26 if has_caption else 0) + 10
    height = top + body_h + (26 if note else 6)
    parts = []
    if heading:
        parts.append(f'<text x="24" y="34" font-weight="700" fill="#1f2937">{escape(heading)}</text>')
    pw = (width - 20) / len(trees)
    for k, (t, out) in enumerate(zip(trees, panels)):
        px = 10 + k * pw
        n = len(out)
        slot = pw / max(n, 1)
        posn = {}
        for node, depth, i in out:
            posn[id(node)] = (px + (i + 0.5) * slot, top + 22 + depth * level_h)
        r = 17 if slot >= 38 else 14
        # edges first
        for node, depth, i in out:
            x, y = posn[id(node)]
            for child in (node['left'], node['right']):
                if child is not None:
                    cx, cy = posn[id(child)]
                    tone = child.get('edge') or 'grey'
                    sw = 3 if tone in ('green', 'red', 'blue', 'amber') else 1.6
                    dash = ' stroke-dasharray="5 4"' if tone == 'faded' else ''
                    parts.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" '
                                 f'stroke="{EDGE[tone]}" stroke-width="{sw}"{dash}/>')
        for node, depth, i in out:
            x, y = posn[id(node)]
            fill, stroke, color = TONES[node['tone']]
            sw = 2 if node['tone'] in ('green', 'red', 'blue', 'amber') else 1
            label = node['label']
            w = max(2 * r, 12 + 8 * len(label))
            parts.append(f'<rect x="{x - w / 2:.1f}" y="{y - r:.1f}" width="{w}" height="{2 * r}" rx="{r}" '
                         f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
            fs = 14 if r == 17 else 12
            parts.append(f'<text x="{x:.1f}" y="{y + fs / 3 + 1:.1f}" text-anchor="middle" font-size="{fs}" '
                         f'font-weight="700" fill="{color}">{escape(label)}</text>')
            if node['sub'] is not None and sub_below:
                parts.append(f'<text x="{x:.1f}" y="{y + r + 13:.1f}" text-anchor="middle" font-size="11" '
                             f'font-weight="700" fill="{INK["muted"]}" stroke="#ffffff" stroke-width="3" '
                             f'paint-order="stroke">{escape(str(node["sub"]))}</text>')
            elif node['sub'] is not None:
                parts.append(f'<text x="{x + w / 2 + 3:.1f}" y="{y - r + 4:.1f}" font-size="11" font-weight="700" '
                             f'fill="{INK["muted"]}" font-family="{MONO}">{escape(str(node["sub"]))}</text>')
        if t.get('caption'):
            parts.append(f'<text x="{px + pw / 2:.1f}" y="{top + body_h - 8:.1f}" text-anchor="middle" '
                         f'font-size="13" font-weight="700" fill="{INK["muted"]}">{escape(t["caption"])}</text>')
        if k:
            parts.append(f'<line x1="{px:.1f}" y1="{top}" x2="{px:.1f}" y2="{top + body_h - 4}" '
                         f'stroke="#e7e5e4" stroke-dasharray="4 4"/>')
    if note:
        parts.append(f'<text x="24" y="{top + body_h + 14}" font-size="13" fill="{INK[note_tone]}">{escape(note)}</text>')
    body = '\n  '.join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height:.0f}" width="{width}" '
        f'height="{height:.0f}" font-family="{FONT}" font-size="14">\n'
        f'  <title>{escape(alt)}</title>\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1:.0f}" rx="12" fill="#ffffff" stroke="#d6d3d1"/>\n'
        f'  {body}\n</svg>\n'
    )


def write(path, trees, alt, **kw):
    if '[' in alt or ']' in alt:
        raise ValueError('alt text must not contain [ or ]')
    open(path, 'w', encoding='utf-8', newline='\n').write(svg(trees, alt, **kw))
    return alt
