"""Chapter 23 diagrams: the naive scan, the prefix function and a KMP shift, a rolling window, and a trie."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402
import strip  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')
TEXT, PAT = 'a cococoa please', 'cocoa'


def attempt(start, label):
    cells, hl = [''] * len(TEXT), {}
    for k, ch in enumerate(PAT):
        cells[start + k] = ch
    k = 0
    while k < len(PAT) and TEXT[start + k] == PAT[k]:
        hl[start + k] = 'green'
        k += 1
    if k < len(PAT):
        hl[start + k] = 'red'
        for j in range(start + k + 1, start + len(PAT)):
            hl[j] = 'faded'
    return dict(label=label, cells=cells, hl=hl, index=False), k


# 23.1 naive scan: starts 2, 3, 4
rows = [dict(label='text', cells=list(TEXT), hl={}, index=True)]
for s in (2, 3, 4):
    row, k = attempt(s, f'start {s}')
    rows.append(row)
assert k == len(PAT)
rows[-1]['note'] = 'Start 2 matches 4 letters, then fails; start 4 matches all 5.'
rows[-1]['note_tone'] = 'ink'
strip.write(os.path.join(IMG, 'naive-scan.svg'), rows,
            'The naive scan looking for cocoa in the text: a cococoa please. At start 2 the letters c, o, c, o match '
            'and the fifth, a against c, fails. At start 3 the first letter fails at once. At start 4 all five letters '
            'match.',
            heading='Naive scan: try every start, compare letter by letter', label_w=56)

# 23.2 prefix function of cocoa, and the KMP shift after the failure at start 2
PI = [0, 0, 1, 2, 0]
rows = [dict(label='pattern', cells=list(PAT), hl={}, index=True),
        dict(label='pi', cells=[str(p) for p in PI], hl={2: 'blue', 3: 'blue'},
             note='pi[3] = 2: "coco" ends with "co", which is also how it starts.', note_tone='blue')]
strip.write(os.path.join(IMG, 'prefix-function.svg'), rows,
            'The prefix function of cocoa: 0, 0, 1, 2, 0. For example, pi at index 3 is 2, because coco ends with co, '
            'which is also how it starts.',
            heading='The prefix function of "cocoa"', label_w=64, cell=48)

before, _ = attempt(2, 'before')
after = dict(label='after', cells=[''] * 4 + list(PAT) + [''] * 7,
             hl={4: 'blue', 5: 'blue', 6: 'green', 7: 'green', 8: 'green'}, index=False,
             note='Blue: "co" is kept, not re-read. The scan carries on at the same text letter.', note_tone='blue')
strip.write(os.path.join(IMG, 'kmp-shift.svg'),
            [dict(label='text', cells=list(TEXT), hl={}, index=True), before, after],
            'A KMP shift. Matching cocoa from text index 2, the letters c, o, c, o match and the fifth fails at text '
            'index 6. Since pi of 3 is 2, the pattern slides so its first two letters, c and o, sit on text indexes 4 '
            'and 5, already known to match. Comparing carries on at text index 6, and the pattern matches there.',
            heading='After a mismatch, slide by the prefix function', label_w=56)

# 23.3 a rolling window over the order note
NOTE = 'oat milk, no nuts'
rows = [dict(label='window', cells=list(NOTE), hl={i: 'amber' for i in range(0, 4)}, index=True, window=(0, 3, 'amber'),
             note='hash of "oat " from scratch: 4 letters of work', note_tone='amber'),
        dict(label='next', cells=list(NOTE), hl={0: 'faded'} | {i: 'blue' for i in range(1, 5)}, index=False,
             window=(1, 4, 'blue'),
             note='roll: remove "o", shift, add "m": O(1) work for every later window', note_tone='blue')]
strip.write(os.path.join(IMG, 'rolling-hash.svg'), rows,
            'A window of 4 letters sliding along the note: oat milk, no nuts. The first window, oat and a space, is '
            'hashed from scratch. The next window drops o from the front and adds m at the back, updating the hash in '
            'constant time.',
            heading='Rolling hash: slide one letter, update in O(1)', label_w=66)

# 23.4 a trie for tea, teacake, tart, toast
nodes = {'root': dict(x=30, y=120, label='·', tone='blue')}
edges = []


def chain(prefix, word, y, start_x, parent, ends):
    x = start_x
    for i, ch in enumerate(word):
        key = prefix + word[:i + 1]
        nodes[key] = dict(x=x, y=y, label=ch, tone='green' if key in ends else 'grey',
                          sub=key if key in ends else None)
        edges.append((parent, key, None))
        parent, x = key, x + 62
    return parent


ENDS = {'tea', 'teacake', 'tart', 'toast'}
chain('', 't', 120, 92, 'root', ENDS)
chain('t', 'eacake', 40, 154, 't', ENDS)
chain('t', 'oast', 120, 154, 't', ENDS)
chain('t', 'art', 200, 154, 't', ENDS)
graph.write(os.path.join(IMG, 'menu-trie.svg'), nodes, edges,
            'A trie holding tea, teacake, tart and toast. From the root, one edge leads to t. From t, three paths branch: '
            'e, a, c, a, k, e; o, a, s, t; and a, r, t. Green nodes end a whole word: the a of tea, the last e of '
            'teacake, the last t of toast and the last t of tart.',
            heading='A trie: words that start alike share a path', directed=True,
            notes=[('Green: a whole word ends here. tea and teacake share t, e, a.', 'muted')])
print('ok')
