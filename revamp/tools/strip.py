"""Draws "array strip" diagrams (copied from the Coding Problems course, tools/strip.py): rows of cells with highlights, a window bracket, pointers and a note.

Used by tools/diagrams/<slug>.py scripts, which write SVGs into content/images/.

    row = dict(
        label='step 1',                 # left of the row
        cells=['c', 'a', 'd'],          # cell texts
        index=True,                     # small index under each cell
        hl={0: 'green', 2: 'red'},      # cell colours: green, red, blue, amber, grey, faded
        window=(0, 1, 'green'),         # bracket under cells l..r (inclusive)
        ptr={0: ('L', 'blue'), 2: ('R', 'red')},   # labels above cells
        note='text', note_tone='green', # line under the row; tones as above or 'ink'
    )
    svg(title, rows, alt, heading=None)
"""
from html import escape

TONES = {
    'green': ('#dcfce7', '#16a34a', '#166534'),
    'red': ('#ffe4e6', '#e11d48', '#9f1239'),
    'blue': ('#dbeafe', '#2563eb', '#1e40af'),
    'amber': ('#fef3c7', '#d97706', '#92400e'),
    'grey': ('#f5f5f4', '#a8a29e', '#1f2937'),
    'faded': ('#ffffff', '#e7e5e4', '#d6d3d1'),
    'black': ('#292524', '#0c0a09', '#fafaf9'),
}
INK = {'ink': '#1f2937', 'muted': '#78716c', 'green': '#166534', 'red': '#be123c', 'blue': '#1d4ed8', 'amber': '#b45309'}
FONT = 'system-ui, -apple-system, Segoe UI, sans-serif'
MONO = 'ui-monospace, Consolas, monospace'


def svg(rows, alt, heading=None, width=560, cell=None, label_w=70):
    n = max(len(r['cells']) for r in rows)
    cw = cell or min(48, (width - label_w - 30) // n)
    gap = 4 if cw >= 30 else 2
    x0 = label_w + 10
    parts = []
    y = 20
    if heading:
        parts.append(f'<text x="24" y="{y + 14}" font-weight="700" fill="#1f2937">{escape(heading)}</text>')
        y += 30
    for r in rows:
        top = y + (18 if r.get('ptr') else 4)
        h = 38
        if r.get('label'):
            parts.append(f'<text x="24" y="{top + h / 2 + 5}" font-size="12" font-weight="700" fill="#78716c">{escape(r["label"])}</text>')
        for i, text in enumerate(r['cells']):
            fill, stroke, color = TONES[r.get('hl', {}).get(i, 'grey')]
            x = x0 + i * cw
            sw = 2 if r.get('hl', {}).get(i) in ('green', 'red', 'blue', 'amber') else 1
            dash = ' stroke-dasharray="4 3"' if r.get('hl', {}).get(i) == 'faded' else ''
            parts.append(f'<rect x="{x}" y="{top}" width="{cw - gap}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}/>')
            fs = 17 if cw >= 34 else 14 if cw >= 24 else 11
            shown = '␣' if text == ' ' else text
            parts.append(f'<text x="{x + (cw - gap) / 2}" y="{top + h / 2 + fs / 3}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{color}" font-family="{MONO}">{escape(shown)}</text>')
            if r.get('index', True):
                parts.append(f'<text x="{x + (cw - gap) / 2}" y="{top + h + 13}" text-anchor="middle" font-size="10" fill="#a8a29e">{i}</text>')
        for i, (lab, tone) in r.get('ptr', {}).items():
            x = x0 + i * cw + (cw - gap) / 2
            parts.append(f'<text x="{x}" y="{top - 5}" text-anchor="middle" font-size="12" font-weight="700" fill="{TONES[tone][1]}">{escape(lab)}</text>')
        bottom = top + h + (16 if r.get('index', True) else 4)
        if r.get('window'):
            l, rr, tone = r['window']
            xa, xb = x0 + l * cw, x0 + rr * cw + cw - gap
            c = TONES[tone][1]
            parts.append(f'<path d="M{xa} {bottom} v6 H{xb} v-6" fill="none" stroke="{c}" stroke-width="2"/>')
            bottom += 8
        if r.get('note'):
            parts.append(f'<text x="{x0}" y="{bottom + 15}" font-size="13" fill="{INK[r.get("note_tone", "ink")]}">{escape(r["note"])}</text>')
            bottom += 20
        y = bottom + 14
    height = y + 6
    body = '\n  '.join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="{FONT}" font-size="14">\n'
        f'  <title>{escape(alt)}</title>\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="#ffffff" stroke="#d6d3d1"/>\n'
        f'  {body}\n</svg>\n'
    )


def write(path, rows, alt, **kw):
    if '[' in alt or ']' in alt:
        raise ValueError('alt text must not contain [ or ]')
    open(path, 'w', encoding='utf-8', newline='\n').write(svg(rows, alt, **kw))
    return alt
