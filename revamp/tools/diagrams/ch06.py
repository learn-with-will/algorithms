"""Chapter 6 diagrams: buckets, a collision, chaining and linear probing (computed with the lesson's hash)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402
import strip  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')


def bucket_for(text, size=8):
    h = 0
    for ch in text:
        h = (h * 31 + ord(ch)) % 2**32
    return h % size


assert [bucket_for(n) for n in ['latte', 'mocha', 'scone', 'tea']] == [0, 2, 6, 0]

# 6.1 three puts, then tea overwrites latte
row1 = [''] * 8
for n in ['latte', 'mocha', 'scone']:
    row1[bucket_for(n)] = n
row2 = list(row1)
row2[bucket_for('tea')] = 'tea'
strip.write(os.path.join(IMG, 'hash-buckets.svg'), [
    dict(label='3 puts', cells=row1, index=True, hl={0: 'green', 2: 'green', 6: 'green'},
         note='Each name goes to the bucket its hash picks.', note_tone='muted'),
    dict(label='put tea', cells=row2, hl={0: 'red', 2: 'green', 6: 'green'}, ptr={0: ('tea → 0', 'red')},
         note='tea also hashes to 0 and overwrites latte: a collision.', note_tone='red'),
], 'Eight buckets numbered 0 to 7. First row: latte in bucket 0, mocha in bucket 2, scone in bucket 6. '
   'Second row: tea also hashes to bucket 0 and overwrites latte.',
    heading='Two names, one bucket', cell=54)

# 6.2 chaining: buckets across the top, chains hanging below
xs = [50 + 66 * i for i in range(8)]
nodes = {f'b{i}': dict(x=xs[i], y=25, label=str(i), tone='grey') for i in range(8)}
edges = []
chains = {}
for n in ['latte', 'mocha', 'scone', 'tea']:
    chains.setdefault(bucket_for(n), []).append(n)
for b, names in chains.items():
    prev = f'b{b}'
    for depth, n in enumerate(names):
        nodes[n] = dict(x=xs[b] + (8 if b == 0 else 0), y=95 + 62 * depth, tone='amber' if n == 'tea' else 'green')
        edges.append((prev, n, None, 'amber' if n == 'tea' else 'grey'))
        prev = n
graph.write(os.path.join(IMG, 'hash-chaining.svg'), nodes, edges,
            'Eight buckets numbered 0 to 7. Bucket 0 holds a chain of two pairs, latte then tea. Bucket 2 holds '
            'mocha and bucket 6 holds scone. The other buckets are empty.',
            heading='Chaining: each bucket keeps a list', directed=True,
            notes=[('tea joins latte in bucket 0. A lookup checks the short list in one bucket.', 'muted')])

# 6.2 linear probing
slots = [''] * 8
home = {}
for n in ['latte', 'mocha', 'scone', 'tea']:
    i = home[n] = bucket_for(n)
    while slots[i]:
        i = (i + 1) % 8
    slots[i] = n
assert slots.index('tea') == 1
strip.write(os.path.join(IMG, 'hash-probing.svg'), [
    dict(label='probing', cells=slots, index=True, hl={0: 'green', 1: 'amber', 2: 'green', 6: 'green'},
         ptr={0: ('tea home', 'amber'), 1: ('tea', 'amber')},
         note='tea hashes to 0, finds latte there, and steps on to slot 1.', note_tone='amber'),
], 'Eight slots. latte sits in slot 0. tea also hashes to 0, finds it taken, and moves to slot 1. '
   'mocha is in slot 2 and scone in slot 6.',
    heading='Open addressing: one key per slot', cell=54)
print('ok')
