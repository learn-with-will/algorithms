"""Chapter 4 diagrams: a singly linked chain, a doubly linked ring with a sentinel, reversing links."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from graph import write  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

# 4.1 head -> 1041 -> 1042 -> 1043 -> None
write(os.path.join(IMG, 'linked-list-chain.svg'), {
    'head': dict(x=60, y=30, tone='blue'),
    '1041': dict(x=170, y=30, tone='green'),
    '1042': dict(x=285, y=30),
    '1043': dict(x=400, y=30),
    'None': dict(x=505, y=30, tone='faded'),
}, [
    ('head', '1041', None, 'blue'),
    ('1041', '1042', None),
    ('1042', '1043', None),
    ('1043', 'None', None),
], 'A chain of three nodes: head points to 1041, 1041 points to 1042, 1042 points to 1043, '
   'and 1043 points to None.',
    heading='A singly linked list: every node knows only the next one', directed=True,
    notes=[('The list stores only head. Reaching 1043 means following two links from 1041.', 'muted')])

# 4.2 sentinel ring: sentinel <-> 1041 <-> 1042 <-> 1043 <-> sentinel
write(os.path.join(IMG, 'doubly-linked-sentinel.svg'), {
    'sentinel': dict(x=280, y=25, tone='amber'),
    '1041': dict(x=110, y=120, tone='green'),
    '1042': dict(x=280, y=120),
    '1043': dict(x=450, y=120, tone='green'),
}, [
    ('sentinel', '1041', 'next', 'amber'),
    ('1041', '1042', None),
    ('1042', '1043', None),
    ('1043', 'sentinel', 'next', 'amber'),
], 'A ring of four nodes. The sentinel node links forward to 1041, 1041 to 1042, 1042 to 1043, and 1043 '
   'back to the sentinel. Every link also has a matching link in the other direction.',
    heading='A doubly linked list with a sentinel', directed=True,
    notes=[('Arrows show next links; each one has a prev link going the other way.', 'muted'),
           ('The sentinel holds no order: its next is the first ticket, its prev the last.', 'muted')])

# 4.3 reversing: after two steps, prev holds a reversed piece and current the rest
write(os.path.join(IMG, 'reverse-three-pointers.svg'), {
    'None': dict(x=50, y=30, tone='faded'),
    '1041': dict(x=150, y=30, tone='green'),
    '1042': dict(x=250, y=30, tone='green', sub='prev', sub_tone='green'),
    '1043': dict(x=360, y=30, tone='blue', sub='current', sub_tone='blue'),
    '1044': dict(x=470, y=30),
}, [
    ('1041', 'None', None, 'green'),
    ('1042', '1041', None, 'green'),
    ('1043', '1044', None),
], 'Four ticket nodes being reversed. 1042 now points back to 1041, which points to None. prev is on 1042, '
   'current is on 1043, and 1043 still points forward to 1044.',
    heading='Halfway through reversing the rail', directed=True,
    notes=[('Green links are already reversed. Save current.next before turning the next link.', 'muted')])
print('ok')
