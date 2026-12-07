"""Chapter 14 diagrams: a right rotation, a double rotation, the four AVL cases, a red-black tree."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bintree import N, write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')


def inorder(n):
    return inorder(n['left']) + [n['label']] + inorder(n['right']) if n else []


# 14.1 right rotation at mocha: chai comes up, latte moves across
before = N('3.60', N('2.90', N('2.50', sub='tea'), N('3.20', tone='amber', sub='latte'), tone='blue', sub='chai'),
           N('4.50', sub='cake'), tone='green', sub='mocha')
after = N('2.90', N('2.50', sub='tea'),
          N('3.60', N('3.20', tone='amber', sub='latte'), N('4.50', sub='cake'), tone='green', sub='mocha'),
          tone='blue', sub='chai')
assert inorder(before) == inorder(after)
write(os.path.join(IMG, 'rotate-right.svg'),
      [dict(root=before, caption='before'), dict(root=after, caption='after rotate_right(mocha)')],
      'A right rotation at mocha. Before, mocha at 3.60 is the root with chai at 2.90 on its left; chai has tea and '
      'latte below it. After, chai is the root, tea stays on its left, mocha becomes its right child, and latte '
      'at 3.20 moves across to become the left child of mocha. Read left to right, the prices are in the same order.',
      heading='A rotation lifts one child and keeps the order', sub_below=True, level_h=62,
      note='latte (3.20) changes parent: from chai\'s right to mocha\'s left. Inorder is unchanged.', note_tone='muted')

# 14.1 a double rotation: 3.20, then 2.50, then 2.90 makes a zig-zag
s1 = N('3.20', N('2.50', None, N('2.90', tone='amber'), tone='blue'), None, tone='red')
s2 = N('3.20', N('2.90', N('2.50', tone='blue'), None, tone='amber'), None, tone='red')
s3 = N('2.90', N('2.50', tone='blue'), N('3.20'), tone='amber')
assert inorder(s1) == inorder(s2) == inorder(s3)
write(os.path.join(IMG, 'double-rotation.svg'),
      [dict(root=s1, caption='zig-zag'), dict(root=s2, caption='rotate left at 2.50'),
       dict(root=s3, caption='rotate right at 3.20')],
      'A double rotation in three steps. First a zig-zag: 3.20 at the top, 2.50 as its left child, and 2.90 as the '
      'right child of 2.50. Rotating left at 2.50 straightens it into a line 3.20, 2.90, 2.50. Rotating right at '
      '3.20 then makes 2.90 the root with 2.50 and 3.20 as its children.',
      heading='A zig-zag needs two rotations', level_h=62)

# 14.2 the four AVL cases, on keys a < b < c, with the fix for each
cases = [
    (N('c', N('b', N('a')), tone='red'), 'LL: rotate right'),
    (N('a', None, N('b', None, N('c')), tone='red'), 'RR: rotate left'),
    (N('c', N('a', None, N('b')), tone='red'), 'LR: left, then right'),
    (N('a', None, N('c', N('b')), tone='red'), 'RL: right, then left'),
]
write(os.path.join(IMG, 'avl-four-cases.svg'), [dict(root=r, caption=c) for r, c in cases],
      'The four shapes that unbalance an AVL node, each on keys a, b, c. Left-left: c over b over a, fixed by one '
      'right rotation. Right-right: a, b, c going right, fixed by one left rotation. Left-right: c with a on its '
      'left and b under a on the right, fixed by a left then a right rotation. Right-left is its mirror image.',
      heading='The four unbalanced shapes; every fix ends with b on top', level_h=56)

# 14.3 a red-black tree on the cafe prices, checked against the rules
R, B = 'red', 'black'
rb = N('3.20', N('2.80', N('2.50', N('1.80', tone=R), None, tone=B), N('2.90', None, N('3.00', tone=R), tone=B), tone=R),
       N('3.60', N('3.40', tone=B), N('4.50', N('3.90', tone=R), None, tone=B), tone=R), tone=B)


def black_height(n):
    if n is None:
        return 1
    for child in (n['left'], n['right']):
        assert not (n['tone'] == R and child and child['tone'] == R), 'red child of red'
    left, right = black_height(n['left']), black_height(n['right'])
    assert left == right, 'black heights differ'
    return left + (n['tone'] == B)


assert rb['tone'] == B and black_height(rb) == 3
assert inorder(rb) == sorted(inorder(rb), key=float)
write(os.path.join(IMG, 'red-black-tree.svg'), [dict(root=rb)],
      'A red-black tree of ten prices. The root 3.20 is black. Its children 2.80 and 3.60 are red, and each has '
      'two black children: 2.50 and 2.90, and 3.40 and 4.50. The leaves 1.80, 3.00 and 3.90 are red. Every path '
      'from the root down to a missing child passes exactly two black nodes.',
      heading='A red-black tree: no red node has a red child', level_h=60,
      note='Every path from the root down to an empty spot passes 2 black nodes.', note_tone='muted')
print('ok')
