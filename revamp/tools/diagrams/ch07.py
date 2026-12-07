"""Chapter 7 diagrams: the nested menu as a tree of totals, and the call stack at its deepest."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import graph  # noqa: E402

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'content', 'images')

menu = {
    "drinks": {"coffee": {"latte": 320, "mocha": 360}, "tea": {"green": 250, "chai": 290}},
    "food": {"scone": 280, "cakes": {"brownie": 300}},
}


def total(m):
    return sum(total(v) if isinstance(v, dict) else v for v in m.values())


pos = {'menu': (280, 25), 'drinks': (170, 95), 'food': (420, 95), 'coffee': (90, 165), 'tea': (250, 165),
       'scone': (370, 165), 'cakes': (480, 165), 'latte': (50, 235), 'mocha': (130, 235), 'green': (210, 235),
       'chai': (290, 235), 'brownie': (480, 235)}
nodes, edges = {}, []


def walk(name, value):
    x, y = pos[name]
    cents = total(value) if isinstance(value, dict) else value
    nodes[name] = dict(x=x, y=y, tone='blue' if isinstance(value, dict) else 'green', sub=f'{cents / 100:.2f}',
                       sub_tone='blue' if isinstance(value, dict) else 'green')
    if isinstance(value, dict):
        for k, v in value.items():
            edges.append((name, k, None))
            walk(k, v)


walk('menu', menu)
assert nodes['menu']['sub'] == '18.00' and nodes['drinks']['sub'] == '12.20'
graph.write(os.path.join(IMG, 'menu-recursion-tree.svg'), nodes, edges,
            'The menu as a tree. menu totals 18.00, made of drinks 12.20 and food 5.80. drinks holds coffee 6.80 '
            'and tea 5.40; food holds scone 2.80 and cakes 3.00. The leaves are latte, mocha, green, chai, scone '
            'and brownie with their prices.',
            heading='Each category totals its children', directed=True,
            notes=[('Blue: categories, the recursive case. Green: prices, the base case.', 'muted')])

# 7.2 the call stack while total(coffee) is running
graph.write(os.path.join(IMG, 'call-stack-frames.svg'), {
    'top': dict(x=280, y=25, tone='green', label='total(coffee)', sub='result = 320, adding mocha',
                sub_tone='green'),
    'mid': dict(x=280, y=95, tone='amber', label='total(drinks)', sub='result = 0, waiting for coffee',
                sub_tone='amber'),
    'bottom': dict(x=280, y=165, tone='grey', label='trace_total.py', sub='waiting for drinks'),
}, [], 'Three frames stacked up. At the top, total of coffee is running with result 320. Below it, total of '
       'drinks waits with result 0. At the bottom, the script itself waits.',
    heading='The call stack while total(coffee) runs',
    notes=[('Only the top frame runs. When it returns, its frame is popped', 'muted'),
           ('and total(drinks) carries on from where it stopped.', 'muted')])
print('ok')
