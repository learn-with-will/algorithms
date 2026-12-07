# Algorithms course outline

Generated from `revamp/outline.json` by `revamp/build.py`. Status: ⬜ to write, ✅ written and checked.
"Old bites" become `aliases` (old URLs and progress move to the new lesson); "Old lessons" are the React-era lessons in `legacy.json`.

## Track: Foundations (beginner)

_What an algorithm is, how to measure its cost, and the structures every program leans on: lists, linked lists, stacks, queues, hash tables and recursion._

### 1. Algorithms

_What an algorithm is, how to write one down, and how to know it is right._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 1.1 | **Algorithms** | `what-is-an-algorithm` | Concept | Corner Café's "is oat milk on the menu?" check as an algorithm: exact steps that always finish; problem vs instance; input and output; writing steps as plain words, pseudocode and Python; Euclid's GCD as the oldest example. | `what-is-an-algorithm`, `problems-and-instances`, `pseudocode-and-specification` | L1 | ✅ |
| 1.2 | **Correctness** | `correctness` | Concept | How to know an algorithm is right: preconditions and what happens when they're broken; a loop invariant (true before, kept by every pass, useful at the end) traced on "find the cheapest item"; testing against a slow, obvious version on random inputs. | `correctness-and-loop-invariants`, `loop-invariant-in-action`, `guarding-preconditions` | L1 | ✅ |

### 2. Running time

_Counting the steps an algorithm takes, Big-O notation, and the growth rates you meet most._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 2.1 | **Counting steps** | `counting-steps` | Concept | Why a stopwatch misleads; counting the comparisons linear search makes on the day's orders as the list grows (real counts from a run); best, worst and average case. | `linear-search-and-sentinel-search` | L9 | ✅ |
| 2.2 | **Big-O notation** | `big-o-notation` | Concept | Keep the fastest-growing term, drop the constants; the formal "c and n₀" definition in plain text; O as an upper bound, Ω and Θ in one short section; why O(n) is not "slow". | `asymptotic-notation-big-o`, `omega-and-theta-notation` | L2 | ✅ |
| 2.3 | **Growth rates** | `growth-rates` | Concept | O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), O(n!) with step counts for n = 10, 1,000 and 1,000,000; a rough guide to how big n can get; memory use (extra space, in place). | `common-complexity-classes`, `space-complexity-and-auxiliary-memory` | L2 | ✅ |

### 3. Arrays

_Python lists as arrays: what each operation costs, how they grow, and two techniques built on them._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 3.1 | **Arrays** | `arrays` | Hands-on | The day's orders in a Python list: one block of memory holding references, so indexing is O(1); inserting or deleting in the middle shifts everything after it; slices copy; a cost table for list operations. | `contiguous-memory-and-indexing`, `array-insertion-and-deletion-costs`, `list-slicing-and-copy-overheads` | L3 | ✅ |
| 3.2 | **Dynamic arrays** | `dynamic-arrays` | Hands-on | How a list grows when it is full (watch sys.getsizeof jump); why append is O(1) amortized; building lists with append, comprehensions and [0] * n, and the [[0] * n] * m trap. | `dynamic-array-geometric-growth`, `amortized-analysis-fundamentals`, `preallocating-and-building-arrays` | L2, L3 | ✅ |
| 3.3 | **Two pointers and sliding windows** | `two-pointers-and-sliding-windows` | Hands-on | Two drinks that use up a gift card exactly (sorted prices, one pointer at each end: O(n²) becomes O(n)); the busiest hour of sales with a window that slides instead of re-adding; links to the Coding Problems course. | *(new)* |  | ✅ |

### 4. Linked lists

_Chains of nodes: singly and doubly linked lists, sentinels, and reversing a list safely._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 4.1 | **Linked lists** | `linked-lists` | Hands-on | The kitchen's ticket rail as a chain of nodes (value + next); walking the chain; insert and delete at the front in O(1); why reaching item i is O(n); Python list vs linked list. | `singly-linked-list-nodes`, `linked-list-insert-and-delete` | L4 | ✅ |
| 4.2 | **Doubly linked lists** | `doubly-linked-lists` | Hands-on | Links both ways so a ticket can leave from the middle in O(1); a sentinel node removes the empty-list special cases; collections.deque is built from linked blocks. | `doubly-linked-lists`, `sentinel-nodes-for-edge-cases` | L4 | ✅ |
| 4.3 | **A list that loses its tail** | `lost-list-tail` | Fix it | Reversing the ticket rail leaves one ticket: next was overwritten before it was saved; the fix with three pointers (stepped diagram); the recursive version and its depth limit. | `reversing-a-linked-list` | L4 | ✅ |

### 5. Stacks and queues

_Last in, first out and first in, first out: undo, brackets, waiting orders and monotonic stacks._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 5.1 | **Stacks** | `stacks` | Hands-on | Last in, first out: the kiosk's undo button with append and pop; checking the brackets in a promo rule such as (latte and (before 10 or member)). | `lifo-stack-operations`, `balanced-brackets-with-stacks` | L5 | ✅ |
| 5.2 | **Queues** | `queues` | Hands-on | First in, first out: orders waiting for the barista; collections.deque vs list.pop(0) measured on 100,000 orders; queue.Queue is for threads (one line). | `fifo-queue-operations`, `collections-deque-vs-list-pop0` | L5 | ✅ |
| 5.3 | **Monotonic stacks** | `monotonic-stacks` | Hands-on | "How many days until sales beat today?" in O(n) instead of O(n²): a stack kept in order, traced step by step. | `monotonic-stack-technique` | L5 | ✅ |

### 6. Hash tables

_Hash tables behind dict and set: buckets, collisions, resizing, and what makes them slow._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 6.1 | **Hash tables** | `hash-tables` | Hands-on | Price lookup by name in O(1) on average: hash → bucket; dict and set; what can be a key (hashable, __hash__ and __eq__ agree); Counter for best sellers. | `hash-function-principles` | L6 | ✅ |
| 6.2 | **Collisions** | `hash-collisions` | Hands-on | Two names, one bucket: chaining vs open addressing (a tiny table of each); load factor and resizing; what CPython's dict does (open addressing, grows at 2/3 full, keeps insertion order). | `collision-resolution-by-chaining`, `open-addressing-and-probing`, `load-factor-and-dynamic-rehashing` | L6 | ✅ |
| 6.3 | **A dictionary that got slow** | `slow-dictionary` | Fix it | Loyalty-card lookups crawl: a __hash__ that returns one value (measured); hash flooding and randomized string hashing (SipHash-1-3, PYTHONHASHSEED); a key that changes after it was stored. | `hash-table-worst-case-pitfalls` | L6 | ✅ |

### 7. Recursion

_Functions that call themselves, the call stack behind them, and turning recursion into loops._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 7.1 | **Recursion** | `recursion` | Hands-on | Total price of a nested menu (categories inside categories): base case and recursive case; trusting the recursive call. | `anatomy-of-a-recursive-function` | L7 | ✅ |
| 7.2 | **The call stack** | `call-stack` | Concept | Each call gets a frame: a stepped diagram of total() going down and coming back; RecursionError at the default limit of 1,000; why raising the limit can crash Python. | `call-stack-and-activation-frames`, `recursion-depth-limits-in-python` | L7 | ✅ |
| 7.3 | **Recursion and loops** | `recursion-and-loops` | Hands-on | Python has no tail-call optimization; turning recursion into a loop, and into a loop with an explicit stack (the nested menu again); when recursion is still clearer. | `tail-recursion-and-iteration` | L7 | ✅ |
| 7.4 | **Project: the order counter** | `project-order-counter` | Project | Orders join a queue, are looked up by number in a dict, the last action is undone with a stack, a nested menu is priced recursively; a test counts steps to show dict lookups stay flat while list search grows. | *(new)* |  | ✅ |

## Track: Searching, sorting and trees (intermediate)

_Finding things fast, putting things in order, and the tree-shaped structures that keep data sorted while it changes._

### 8. Binary search

_Binary search, the bugs it is famous for, Python's bisect module and searching for answers._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 8.1 | **Binary search** | `binary-search` | Hands-on | Finding a price among 1,000 sorted ones by halving: low, high, mid and the invariant; O(log n) (10 steps for 1,000, 20 for 1,000,000); an array strip for each step. | `binary-search-algorithm` | L9 | ✅ |
| 8.2 | **A binary search that never ends** | `endless-binary-search` | Fix it | low = mid loops forever; < vs <= misses the last item; the fix: pick one invariant and keep it; test every position and every gap. | `binary-search-off-by-one-traps` | L9 | ✅ |
| 8.3 | **The bisect module** | `bisect-module` | Hands-on | bisect_left vs bisect_right (the first order at or after 10:00), insort to keep a list sorted (and its O(n) insert), the key= parameter. | `python-bisect-module` | L9 | ✅ |
| 8.4 | **Binary search on answers** | `binary-search-on-answers` | Hands-on | The fewest baristas who finish the morning rush by 9:00: search the answer and test "is k enough?"; when it works (the yes/no flips only once). | `binary-search-on-answer-spaces` | L9 | ✅ |

### 9. Sorting

_Sorting in Python, the simple quadratic sorts, merge sort, and the recurrences that measure it._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 9.1 | **Sorting in Python** | `sorting-in-python` | Hands-on | sorted() vs list.sort(); key= and reverse=; sorting by several fields; stability (by time, then by status); in place vs a new list. | `sorting-stability-explained`, `in-place-sorting-trade-offs` | L8 | ✅ |
| 9.2 | **Simple sorts** | `simple-sorts` | Hands-on | Selection sort (fewest swaps), bubble sort (and why nobody uses it), insertion sort (fast on nearly sorted data, used inside real sorts); O(n²) shown by counting comparisons. | `bubble-sort-mechanics`, `selection-sort-and-write-minimization`, `insertion-sort-and-online-processing` | L8 | ✅ |
| 9.3 | **Merge sort** | `merge-sort` | Hands-on | Merging two branches' sorted sales lists in O(n); divide and conquer; O(n log n) from the recursion tree; stable; the extra O(n) memory. | `divide-and-conquer-paradigm`, `merge-step-mechanics`, `merge-sort-implementation`, `merge-sort-space-trade-off` | L10 | ✅ |
| 9.4 | **Recurrences** | `recurrences` | Concept | Running time written as T(n) = 2T(n/2) + n; solving it with a recursion tree; the master theorem's three cases in plain words (leaves win, levels tie, root wins) and when it doesn't apply. | `divide-and-conquer-recurrence`, `master-theorem-for-divide-and-conquer` | L7, L10 | ✅ |

### 10. Quicksort

_Quicksort, what makes it slow and how to stop that, and quickselect for medians._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 10.1 | **Quicksort** | `quicksort` | Hands-on | Partition around a pivot (Lomuto), recurse on both sides, sort in place; O(n log n) on average; traced with an array strip. | `quicksort-recursion-and-base-cases`, `lomuto-partition-scheme` | L11 | ✅ |
| 10.2 | **A quicksort that slows to a crawl** | `slow-quicksort` | Fix it | Already sorted orders make it O(n²) and hit the recursion limit; fixes: a random pivot, Hoare's partition, three-way partition for many equal keys, recursing on the smaller side first. | `quicksort-worst-case-mitigation`, `hoare-partition-scheme` | L11 | ✅ |
| 10.3 | **Quickselect** | `quickselect` | Hands-on | The median order value without sorting everything: partition and keep one side, O(n) on average; statistics.median and heapq.nsmallest for everyday use. | `quickselect-kth-smallest-element` | L11 | ✅ |

### 11. Sorting without comparisons

_Why comparison sorts stop at n log n, and the counting, radix and bucket sorts that don't compare._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 11.1 | **Counting sort** | `counting-sort` | Hands-on | Why sorts that compare can't beat n log n (the decision tree, in plain words); sorting orders by table number 1–20 by counting; O(n + k); the stable version. | `comparison-sort-lower-bound`, `counting-sort-algorithm` | L16 | ✅ |
| 11.2 | **Radix sort and bucket sort** | `radix-and-bucket-sort` | Hands-on | Six-digit receipt numbers sorted digit by digit (LSD radix sort); bucket sort for evenly spread values; choosing a sort, and what Python's own sort does. | `radix-sort-lsd-and-msd`, `bucket-sort-distribution`, `when-to-use-non-comparison-sorts` | L16 | ✅ |

### 12. Heaps

_Binary heaps, their push and pop operations, and priority queues with heapq._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 12.1 | **Binary heaps** | `binary-heaps` | Hands-on | The order with the earliest pickup time always on top: the heap property; a complete tree stored in a list (children at 2i + 1 and 2i + 2); tree drawing ↔ list. | `binary-heap-properties`, `array-representation-of-heaps` | L12 | ✅ |
| 12.2 | **Heap operations** | `heap-operations` | Hands-on | Push (sift up) and pop (sift down) in O(log n), each with a stepped diagram; building a heap from a list in O(n), not O(n log n). | `sift-up-and-sift-down`, `linear-time-build-heap` | L12 | ✅ |
| 12.3 | **Priority queues** | `priority-queues` | Hands-on | heapq for the kitchen's next order (tuples and tie-breakers); top 3 best sellers with nlargest; heapq.merge; the max-heap functions added in Python 3.14; heapsort in five lines. | `heapsort-and-heapq-module` | L12 | ✅ |

### 13. Binary search trees

_Trees and their walks, binary search trees, deletion, and what happens when a tree loses its balance._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 13.1 | **Trees** | `trees` | Concept | Root, parent, child, leaf, height, depth; binary trees; preorder, inorder, postorder and level-order walks (the nested menu, then a binary tree). | `tree-traversal-orders` | L13 | ✅ |
| 13.2 | **Binary search trees** | `binary-search-trees` | Hands-on | A menu kept sorted while items are added: smaller left, larger right; search and insert in O(height); an inorder walk gives sorted order; "items from €3 to €5". | `binary-search-tree-property`, `bst-search-and-insertion` | L13 | ✅ |
| 13.3 | **Deleting from a binary search tree** | `bst-deletion` | Hands-on | Removing a menu item: a leaf, a node with one child, a node with two children (the successor), each with a tree diagram. | `bst-node-deletion` | L13 | ✅ |
| 13.4 | **A tree that turned into a list** | `unbalanced-tree` | Fix it | Items added in alphabetical order give height n and O(n) searches (measured); fixes: shuffle, rebuild a balanced tree from a sorted list, or a self-balancing tree (next chapter). | `bst-degeneration-to-linked-list` | L13 | ✅ |

### 14. Balanced trees

_Rotations, AVL trees and red-black trees: search trees that stay short._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 14.1 | **Tree rotations** | `tree-rotations` | Hands-on | Left and right rotations change the shape but keep the sorted order; double rotations; before/after diagrams. | `tree-rotations-single-and-double` | L14 | ✅ |
| 14.2 | **AVL trees** | `avl-trees` | Hands-on | The two sides' heights differ by at most 1; balance factors; the four cases (LL, RR, LR, RL) fixed by rotations; height stays about 1.44 log₂ n at most. | `avl-tree-balance-factor`, `avl-rebalancing-four-cases` | L14 | ✅ |
| 14.3 | **Red-black trees** | `red-black-trees` | Concept | The rules and what they guarantee (height ≤ 2 log₂(n + 1)); AVL vs red-black; where each is used; Python has no built-in sorted map (bisect on a list, or the third-party sortedcontainers). | `red-black-tree-invariants`, `avl-vs-red-black-trees` | L14 | ✅ |

### 15. Searching and sorting project

_A project that puts searching, sorting and heaps to work in the café's kitchen._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 15.1 | **Project: the kitchen queue** | `project-kitchen-queue` | Project | Orders arrive with pickup times; a heap picks the next one to make; a sorted menu answers price-range questions with bisect; the end-of-day report sorts by several keys; top sellers with heapq; every part tested against a brute-force version on random orders. | *(new)* |  | ✅ |

## Track: Graphs and algorithm design (advanced)

_Graphs for maps and networks, greedy algorithms, dynamic programming, backtracking, text search, and problems with no known fast algorithm._

### 16. Graphs

_Graphs and how to store them, breadth-first and depth-first search, and topological sort._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 16.1 | **Graphs** | `graphs` | Hands-on | The café's delivery area as a graph: vertices, edges, directed, weighted; adjacency list (a dict of lists) vs adjacency matrix, with their memory and speed costs. | `adjacency-matrix-vs-adjacency-list` | L15 | ✅ |
| 16.2 | **Breadth-first search** | `breadth-first-search` | Hands-on | Visiting the map level by level with a deque; the fewest streets from the café to every customer; rebuilding the route from parent links. | `breadth-first-search-bfs`, `unweighted-shortest-paths-with-bfs` | L15 | ✅ |
| 16.3 | **Depth-first search** | `depth-first-search` | Hands-on | Going as deep as possible, with recursion or a stack; the connected parts of the map; finding a cycle. | `depth-first-search-dfs`, `cycle-detection-and-connectivity` | L15 | ✅ |
| 16.4 | **Topological sort** | `topological-sort` | Hands-on | A catering order's prep steps (grind before brew, bake before slice): an order that respects every arrow; Kahn's algorithm; a cycle means no valid order; graphlib.TopologicalSorter. | *(new)* |  | ✅ |

### 17. Shortest paths

_Fastest routes on a weighted map with Dijkstra's algorithm, and Bellman–Ford for negative weights._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 17.1 | **Dijkstra's algorithm** | `dijkstras-algorithm` | Hands-on | The fastest bike route to each customer, with minutes on every street: relaxation; Dijkstra with heapq (skipping stale entries); O((V + E) log V). | `single-source-shortest-paths-problem`, `dijkstras-algorithm-with-min-heap` | L20 | ✅ |
| 17.2 | **Bellman–Ford** | `bellman-ford` | Hands-on | Why Dijkstra gives a wrong answer once an edge is negative (traced); Bellman–Ford relaxes every edge V − 1 times, O(VE); a round that still improves means a negative cycle. | `why-dijkstra-fails-on-negative-weights`, `bellman-ford-algorithm`, `negative-cycle-detection` | L20 | ✅ |

### 18. Spanning trees

_Union-find, minimum spanning trees, and Kruskal's and Prim's algorithms._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 18.1 | **Union-find** | `union-find` | Hands-on | Which branches are already linked? Disjoint sets with find and union; union by size and path compression; near-constant time (the inverse Ackermann function in one sentence); spotting a cycle. | `disjoint-set-union-find-structure`, `union-by-rank-and-size`, `find-with-path-compression`, `inverse-ackermann-complexity`, `cycle-detection-with-union-find` | L22 | ✅ |
| 18.2 | **Minimum spanning trees** | `minimum-spanning-trees` | Hands-on | Linking five café branches with the least cable: spanning trees and the cut property; Kruskal's algorithm with sorting and union-find. | `minimum-spanning-tree-properties`, `kruskals-algorithm-with-union-find` | L21 | ✅ |
| 18.3 | **Prim's algorithm** | `prims-algorithm` | Hands-on | Growing one tree from a branch with a heap; Kruskal vs Prim (sparse vs dense graphs); a minimum spanning tree is not a shortest-path tree (example). | `prims-algorithm-vertex-expansion`, `kruskal-vs-prim-comparison`, `mst-vs-shortest-paths-differences` | L21 | ✅ |

### 19. Greedy algorithms

_Algorithms that take the best-looking choice: when that works, and when it doesn't._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 19.1 | **Greedy algorithms** | `greedy-algorithms` | Concept | Take the best-looking choice and never look back: making change with euro coins; the greedy-choice property and an exchange argument in plain words; the fractional knapsack (filling a bag of beans by value per gram). | `greedy-choice-property`, `fractional-knapsack-greedy` | L19 | ✅ |
| 19.2 | **Interval scheduling** | `interval-scheduling` | Hands-on | Booking the most events in the café's back room: sort by end time and take what fits; why "shortest first" and "earliest start" fail (counterexamples). | `activity-selection-problem` | L19 | ✅ |
| 19.3 | **Huffman coding** | `huffman-coding` | Hands-on | Shorter codes for common characters in the order log; building the tree with a heap; prefix-free codes; the saving against 8 bits per character. | `huffman-coding-compression` | L19 | ✅ |
| 19.4 | **Change that isn't the fewest coins** | `greedy-change-fails` | Fix it | With coins 1, 3 and 4, greedy pays 6 as 4 + 1 + 1 instead of 3 + 3; why the greedy choice breaks here; fixes: prove the greedy choice first, or use dynamic programming (next chapter). | `when-greedy-fails-vs-dp` | L19 | ✅ |

### 20. Dynamic programming

_Dynamic programming: memoization, tabulation, coin change and the 0/1 knapsack._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 20.1 | **Dynamic programming** | `dynamic-programming` | Concept | Fewest coins tried recursively asks the same small questions again and again (count the calls); overlapping subproblems and optimal substructure; memoization with a dict and with functools.cache. | `overlapping-subproblems`, `optimal-substructure-explained`, `memoization-top-down-dp` | L17 | ⬜ |
| 20.2 | **Tabulation** | `tabulation` | Hands-on | Filling a table from small amounts up: fewest coins bottom-up; rebuilding which coins were used; memoization vs tabulation. | `tabulation-bottom-up-dp`, `coin-change-fewest-coins`, `reconstructing-dp-solutions` | L17, L18 | ⬜ |
| 20.3 | **The 0/1 knapsack** | `knapsack` | Hands-on | Choosing catering items for the most value within a budget, each item at most once: the 2-D table, then a single row; why greedy fails here but works for the fractional version. | `knapsack-0-1-state-and-space-optimization` | L17 | ⬜ |

### 21. Dynamic programming on sequences

_Dynamic programming on sequences: common subsequences, edit distance and increasing runs._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 21.1 | **Longest common subsequence** | `longest-common-subsequence` | Hands-on | What two customers' order histories share, in order: the grid, filling it, rebuilding the subsequence; O(mn). | `longest-common-subsequence-lcs` | L18 | ⬜ |
| 21.2 | **Edit distance** | `edit-distance` | Hands-on | "capucino" → "cappuccino": the fewest inserts, deletes and replacements; the grid; suggesting the menu item a customer meant. | `edit-distance-levenshtein` | L18 | ⬜ |
| 21.3 | **Longest increasing subsequence** | `longest-increasing-subsequence` | Hands-on | The longest run of days with rising sales (days may be skipped): an O(n²) table, then O(n log n) with bisect. | `longest-increasing-subsequence-lis` | L18 | ⬜ |

### 22. Backtracking

_Trying every option in an orderly way: subsets, permutations and pruning._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 22.1 | **Backtracking** | `backtracking` | Hands-on | Every combination of extras within €2: choose, explore, un-choose; the state-space tree; the bug when the un-choose step is missing; subsets and itertools.combinations. | `backtracking-search-state-space`, `state-restoration-the-unchoose-step`, `generate-subsets-and-combinations` | L23 | ⬜ |
| 22.2 | **Permutations and pruning** | `permutations-and-pruning` | Hands-on | Every seating order for four guests; itertools.permutations; cutting dead ends early, shown on N-Queens (boards checked with and without pruning). | `generate-permutations`, `n-queens-placement-and-pruning` | L23 | ⬜ |

### 23. Strings

_Finding text inside text quickly, and tries for prefix search._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 23.1 | **String matching** | `string-matching` | Hands-on | Finding "oat milk" in order notes: the naive scan and its O(nm) worst case; Python's in and str.find for everyday use. | `naive-string-matching-scan` | L24 | ⬜ |
| 23.2 | **Knuth–Morris–Pratt** | `knuth-morris-pratt` | Hands-on | Never re-reading the text: the prefix function (π array) built and traced, then the O(n + m) search. | `kmp-prefix-function-pi-array`, `kmp-search-linear-time-matching` | L24 | ⬜ |
| 23.3 | **Rabin–Karp** | `rabin-karp` | Hands-on | A rolling hash slides along the text; checking real matches after a hash hit; many patterns at once; which string algorithm to use when. | `rabin-karp-rolling-hash`, `string-matching-algorithm-selection` | L24 | ⬜ |
| 23.4 | **Tries** | `tries` | Hands-on | Kiosk autocomplete (typing "la" lists latte and lavender tea): a tree of letters built from dicts; insert, look up, list by prefix; vs sorting plus bisect. | *(new)* |  | ⬜ |

### 24. Hard problems and practice

_Problems with no known fast algorithm, a method for new problems, and the final project._

| # | Lesson | Slug | Kind | Content | Old bites | Old lessons | Status |
|---|---|---|---|---|---|---|---|
| 24.1 | **Hard problems** | `hard-problems` | Concept | The shortest round through every delivery (travelling salesperson): n! routes outgrow any computer; P, NP and NP-complete in plain words; what people do instead (heuristics such as nearest neighbour, approximation, exact search on small inputs). | *(new)* |  | ⬜ |
| 24.2 | **Solving a new problem** | `solving-new-problems` | Concept | A method: restate, small examples, brute force first, find the slow part, pick a structure or technique; a "clue → technique" table across the course; practice with the Coding Problems course. | *(new)* |  | ⬜ |
| 24.3 | **Project: the delivery planner** | `project-delivery-planner` | Project | Bike times between customers (Dijkstra), the catering prep order (topological sort), which orders fit the delivery bag (knapsack), a delivery round (brute force for 7 stops vs nearest neighbour); tests for each part. | *(new)* |  | ⬜ |

## Old React lessons

| Old | Slug | New lessons |
|---|---|---|
| L1 | `algorithmic-thinking-and-correctness` | what-is-an-algorithm, correctness |
| L2 | `big-o-and-complexity-analysis` | big-o-notation, growth-rates, dynamic-arrays |
| L3 | `arrays-and-dynamic-arrays` | arrays, dynamic-arrays |
| L4 | `linked-lists` | linked-lists, doubly-linked-lists, lost-list-tail |
| L5 | `stacks-and-queues` | stacks, queues, monotonic-stacks |
| L6 | `hash-tables` | hash-tables, hash-collisions, slow-dictionary |
| L7 | `recursion-and-the-call-stack` | recursion, call-stack, recursion-and-loops, recurrences |
| L8 | `elementary-sorting` | sorting-in-python, simple-sorts |
| L9 | `linear-and-binary-search` | counting-steps, binary-search, endless-binary-search, bisect-module, binary-search-on-answers |
| L10 | `divide-and-conquer-merge-sort` | merge-sort, recurrences |
| L11 | `quicksort` | quicksort, slow-quicksort, quickselect |
| L12 | `heaps-and-heapsort` | binary-heaps, heap-operations, priority-queues |
| L13 | `binary-search-trees` | trees, binary-search-trees, bst-deletion, unbalanced-tree |
| L14 | `balanced-trees` | tree-rotations, avl-trees, red-black-trees |
| L15 | `graph-representations-and-traversal` | graphs, breadth-first-search, depth-first-search |
| L16 | `non-comparison-sorting` | counting-sort, radix-and-bucket-sort |
| L17 | `dynamic-programming-foundations` | dynamic-programming, tabulation, knapsack |
| L18 | `dynamic-programming-classic-problems` | tabulation, longest-common-subsequence, edit-distance, longest-increasing-subsequence |
| L19 | `greedy-algorithms` | greedy-algorithms, interval-scheduling, huffman-coding, greedy-change-fails |
| L20 | `shortest-paths` | dijkstras-algorithm, bellman-ford |
| L21 | `minimum-spanning-trees` | minimum-spanning-trees, prims-algorithm |
| L22 | `union-find` | union-find |
| L23 | `backtracking` | backtracking, permutations-and-pruning |
| L24 | `string-matching` | string-matching, knuth-morris-pratt, rabin-karp |

**24 chapters, 73 lessons**, 58 written.
