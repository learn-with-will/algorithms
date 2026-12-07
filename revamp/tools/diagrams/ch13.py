"""Chapter 13 diagrams: tree words, the café's search tree, the three deletion cases, a degenerate tree."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bintree import N, write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 13.1 tree words on the six-item tree
t = N('mocha', N('chai', N('brownie', tone='amber', sub='leaf, depth 2'), N('latte', tone='amber', sub='leaf, depth 2'),
                 tone='blue', sub='depth 1'),
      N('scone', None, N('tea', tone='amber', sub='leaf, depth 2'), tone='blue', sub='depth 1'),
      tone='green', sub='root, depth 0')
write(os.path.join(IMG, 'tree-words.svg'), [dict(root=t)],
      'A binary tree of six menu items. mocha is the root at depth 0. Its children are chai and scone at depth 1. '
      'chai has two children, brownie and latte; scone has one right child, tea. brownie, latte and tea are leaves '
      'at depth 2, so the height of the tree is 2.',
      heading='Root, children and leaves', sub_below=True, level_h=70,
      note='Height = the depth of the deepest leaf = 2. chai and its children form a subtree.', note_tone='muted')

# the café's search tree, built by the lesson's own insert order
MENU = [('latte', 320), ('chai', 290), ('mocha', 360), ('tea', 250), ('scone', 280),
        ('brownie', 300), ('cake', 450), ('bagel', 390), ('cookie', 180), ('muffin', 340)]


def insert(root, price, name):
    if root is None:
        return dict(price=price, name=name, left=None, right=None)
    side = 'left' if price < root['price'] else 'right'
    root[side] = insert(root[side], price, name)
    return root


def build(menu):
    root = None
    for name, price in menu:
        root = insert(root, price, name)
    return root


def draw(node, tones=None):
    if node is None:
        return None
    tones = tones or {}
    return N(f"{node['price'] / 100:.2f}", draw(node['left'], tones), draw(node['right'], tones),
             tone=tones.get(node['name'], 'grey'), sub=node['name'])


def find_path(node, price):
    path = []
    while node:
        path.append(node['name'])
        if price == node['price']:
            break
        node = node['left'] if price < node['price'] else node['right']
    return path


cafe = build(MENU)
path = find_path(cafe, 390)
assert path == ['latte', 'mocha', 'cake', 'bagel'], path
write(os.path.join(IMG, 'bst-search-path.svg'),
      [dict(root=draw(cafe, {**{n: 'blue' for n in path[:-1]}, path[-1]: 'green'}))],
      'The café menu as a binary search tree keyed by price. latte at 3.20 is the root. Searching for 3.90 goes '
      'right to mocha at 3.60, right to cake at 4.50, then left to bagel at 3.90: four nodes visited out of ten.',
      heading='Searching for 3.90: right, right, left', sub_below=True, level_h=66,
      note='Smaller prices to the left, bigger to the right, at every node.', note_tone='muted')


# 13.3 deletion cases, computed with the lesson's rules
def delete(node, price):
    if node is None:
        return None
    if price < node['price']:
        node['left'] = delete(node['left'], price)
    elif price > node['price']:
        node['right'] = delete(node['right'], price)
    elif node['left'] is None:
        return node['right']
    elif node['right'] is None:
        return node['left']
    else:
        s = node['right']
        while s['left']:
            s = s['left']
        node['price'], node['name'] = s['price'], s['name']
        node['right'] = delete(node['right'], s['price'])
    return node


def sub_tree(node, name):
    if node is None or node['name'] == name:
        return node
    return sub_tree(node['left'], name) or sub_tree(node['right'], name)


before_leaf = draw(sub_tree(build(MENU), 'tea'), {'cookie': 'red'})
after_leaf = draw(sub_tree(delete(build(MENU), 180), 'tea'))
before_one = draw(sub_tree(build(MENU), 'mocha'), {'cake': 'red', 'bagel': 'green'})
after_one = draw(sub_tree(delete(build(MENU), 450), 'mocha'), {'bagel': 'green'})
write(os.path.join(IMG, 'bst-delete-leaf.svg'),
      [dict(root=before_leaf, caption='delete cookie'), dict(root=after_leaf, caption='after')],
      'Deleting cookie at 1.80, a leaf under tea. It is simply cut off; tea keeps its other child, scone.',
      heading='Case 1: a leaf is cut off', sub_below=True, level_h=62)
write(os.path.join(IMG, 'bst-delete-one-child.svg'),
      [dict(root=before_one, caption='delete cake'), dict(root=after_one, caption='after')],
      'Deleting cake at 4.50, which has one child, bagel at 3.90. bagel moves up into the place of cake, as the '
      'right child of mocha.',
      heading='Case 2: a single child moves up', sub_below=True, level_h=62)

whole = build(MENU)
write(os.path.join(IMG, 'bst-delete-two-children.svg'),
      [dict(root=draw(whole, {'latte': 'red', 'muffin': 'green'}))],
      'Deleting latte, the root, which has two children. Its successor is the smallest price in its right subtree: '
      'go right to mocha, then left as far as possible, reaching muffin at 3.40.',
      heading='Two children: find the successor', sub_below=True, level_h=66,
      note='Successor of 3.20: one step right, then left until you can\'t: muffin, 3.40.', note_tone='muted')
after = delete(build(MENU), 320)
assert after['name'] == 'muffin'
write(os.path.join(IMG, 'bst-delete-after.svg'),
      [dict(root=draw(after, {'muffin': 'green'}))],
      'The tree after deleting latte. muffin at 3.40 has been copied into the root, and the old muffin leaf under '
      'mocha is gone. Every left subtree is still cheaper and every right subtree dearer.',
      heading='After: muffin takes the root, its old leaf is removed', sub_below=True, level_h=66)

# 13.4 a tree built from sorted prices: a long right-leaning line
line = build(sorted(MENU[:6], key=lambda x: x[1]))
write(os.path.join(IMG, 'bst-degenerate.svg'), [dict(root=draw(line))],
      'Six items inserted cheapest first. Each new price is bigger than all before it, so it goes right every time, '
      'and the tree becomes a line six levels deep: 2.50, 2.80, 2.90, 3.00, 3.20, 3.60.',
      heading='Inserted in price order: every item goes right', sub_below=True, level_h=50,
      note='Height 5 for 6 items: searching is no better than scanning a list.', note_tone='red')
print('ok')
