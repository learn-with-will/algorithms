# Algorithms course: revamp plan

Draft, 2026-12-07. Goal: rebuild the Algorithms & Data Structures course in the same **guided**
format as the Design Patterns revamp (and Docker, AWS, Rust, Python before it): an ordered path in
tracks and chapters, lessons named by nouns, plain wording that defines every term before using it,
one running example, every code block run and its output shown, and nothing invented.

**Your choices (2026-12-07):** plain-text math · 73 lessons · script-made SVG diagrams · CPython
3.14 and 3.15. Defaults I picked without asking are in §7.

Nothing has been changed yet. This file is untracked in `algorithms/revamp/`; it moves into the
revamp worktree at step 0.

---

## Context

The live course (`learn-with-will/algorithms`, `origin/main` = `a8b1636`) is a Group A course like
Design Patterns: already a content-only repo on the shared course-shell, in the old **bites** format.
The local `algorithms/` checkout is on `main` = `origin/main`, clean (a local `bites` branch points at
the same commit); the remote has no other branches, so there is no half-done conversion to work around.

| | Today (live `a8b1636`) | After the revamp |
|---|---|---|
| Format | `bites`, 11 topics, no tracks | `format: "guided"`, 3 tracks, 24 chapters |
| Lessons | 121 bites, 467–610 words (64.3k words, ~11k of it filler) | 73 lessons of ~900–1,200 words (6–8 min) |
| Frame | *In one line / The idea / See it / Go deeper / Watch out / Remember* (all 121) | *Why you need it* → noun sections → *Common mistakes* → *Try it* → *Recap* |
| Kinds | concept 44, technique 41, pattern 21, **pitfall 12**, tool 3 | Concept, Hands-on, Project, Fix it |
| Quiz | 146 (50 single, 24 multiple, 24 fill-blank, 24 ordering, 24 match-pair) | ~250 (≥ 8 per chapter), each checked against the new text |
| Glossary | none | `content/glossary.json`, ~120 terms |
| Examples | arrays of made-up numbers; a new setting in almost every bite | one running example: Corner Café (§3), plain numbers only where the café would be forced (N-Queens) |
| Code | 128 Python blocks; 102 bites `print` results that are never shown | every block run on CPython 3.14 and 3.15; output blocks copied from those runs (§5) |
| Math | LaTeX (`$O(n \log n)$`, `$$…$$`) that the shell can't render | plain text: O(n log n), n², log₂ n, ≤ (§1) |
| Diagrams | 39 flow/tree/sequence blocks, mostly decoration | array strips, graph and binary-tree pictures where a picture explains a step (§1) |

**Problems found:**

- **Filler.** 115 of 121 bites contain the same pasted *Go deeper* paragraph with only the topic name
  swapped in ("From an algorithmic engineering perspective, understanding the precise operational
  characteristics of *‹topic›* allows developers to avoid subtle performance degradations…"); 88 also
  have a second stock paragraph ("Furthermore, theoretical complexity bounds must always be
  evaluated…").
- **Math shows as raw LaTeX.** 102 bites use 1,173 `$…$` spans (`$f(n) = O(g(n))$`,
  `$$0 \le f(n) \le c \cdot g(n) \quad \text{for all } n \ge n_0$$`). The shell renders Markdown with
  `marked` and has no math renderer, so learners see the backslashes and dollar signs.
- **Wording.** The first bite a beginner opens calls an algorithm "a precise computational procedure"
  and "a mathematical object independent of any execution environment"; the second lesson opens Big-O
  with the formal c/n₀ definition and adds Ω and Θ before anything has been measured.
- **Order.** Kruskal's algorithm (old lesson 21) uses union-find, taught in lesson 22; divide-and-
  conquer recurrences (lesson 7) come before divide and conquer (lesson 10); non-comparison sorting
  (lesson 16) sits between graphs and dynamic programming; amortized analysis (lesson 2) comes before
  the dynamic arrays it explains.
- **Split by count, not content.** Every old lesson became exactly 5 bites (6 for the first), so
  *Inverse-Ackermann Complexity* is a bite of its own while *Kruskal vs Prim*, *MST vs Shortest Paths*
  and *AVL vs Red-Black* are separate comparison bites; 12 pitfall bites belong in *Common mistakes*
  sections or in a few real *Fix it* lessons.
- **Stale or wrong facts** (checked on CPython 3.14.10 while planning):
  - `heapsort-and-heapq-module` says `heapq` "only provides min-heaps" and suggests the private
    `heapq._heapify_max()`; Python 3.14 has public `heapify_max`, `heappush_max`, `heappop_max`,
    `heapreplace_max` and `heappushpop_max`.
  - `hash-function-principles` says CPython uses SipHash-2-4; `sys.hash_info.algorithm` is
    `siphash13`.
  - `dynamic-array-geometric-growth` says lists "double capacity" in its summary and ~1.125× in its
    body; CPython 3.14 grows a list at lengths 1, 5, 9, 17, 25, 33, 41, 53, 65, 77, 93… (measured).
  - `master-theorem-for-divide-and-conquer` says the theorem "does not apply … if f(n) is not a
    polynomial", while its own case 2 covers n^(log_b a) · logᵏ n; the real gap is between the cases.
- **Code proves little.** All blocks except 10 run, but most only define functions; outputs are never
  shown (one `text` block in the whole course; 30 bites claim outputs in comments). The 10 that fail
  use a class or function defined in another bite (`NameError`).
- **Stale copy.** The home page promises "five-minute bites"; `prompts/` still describes the React app.

---

## 1. Rules for every lesson (from the Design Patterns plan)

- **Titles are nouns** (*Binary search*, *Hash tables*, *The 0/1 knapsack*); Fix-it titles name the
  symptom (*A binary search that never ends*). No "Pitfall:", "vs" or question titles.
- **One topic per lesson, each idea taught once.** Later lessons link back. Every new lesson lists the
  bite slugs it replaces in `aliases` (each of the 121 bites exactly once, checked by `build.py`).
- **Length** 900–1,200 words; split rather than pad.
- **Frame:** *Why you need it* (a real café problem) → noun sections, each opening with
  `> **Key idea:** … **one bold word** …` → *Common mistakes* (1–5) → *Try it* (Hands-on lessons) →
  *Recap* (3–6) → closing line "**You now know …** Next, …".
- **Algorithm lessons** follow one shape: the café problem → the idea in one paragraph → a worked
  example by hand (picture of each step) → the code → its output → cost (time and memory, and *why*)
  → when to use it and what Python already gives you (`sorted`, `bisect`, `heapq`, `dict`,
  `graphlib`, `functools.cache`) → *Try it*.
- **Plain language:** define every term on first use; never use a term a later lesson teaches.
  Myths as `> **You might think:** / > **Actually:**`: "O(1) means fast", "Big-O is the exact time",
  "binary search works on any list", "a hash table lookup is always O(1)", "recursion is slower than a
  loop in every case", "quicksort is always O(n log n)", "greedy is always good enough", "dynamic
  programming is just recursion with a cache", "`x in list` and `x in set` cost the same".
- **Math in plain text:** O(n log n), n², 2ⁿ, log₂ n, ≤, T(n) = 2T(n/2) + n. No LaTeX, no `$`. A
  formula gets a sentence that says it in words.
- **Visuals only where they help** (images are SVG "white cards", readable in dark mode, made by
  scripts in `revamp/tools/` so they can be regenerated):
  - *array strips* (copied from the Coding Problems course's `tools/strip.py`): cells, pointers,
    windows and highlights, one row per step: searches, sorts, two pointers, partitions, DP rows;
  - *graphs* (new `graph.py`): the delivery map with weights and highlighted edges/visited nodes;
  - *binary trees* (new `bintree.py`): heaps, search trees, rotations, Huffman trees (the shell's
    `tree` block can't show left vs right);
  - shell blocks where they fit: stepped `sequence` for the call stack, `tree` for decision guides
    (choosing a sort), `flow` for a pipeline; Markdown tables for step counts and DP grids.
  No ASCII art, no screenshots, at most ~3 images per lesson.
- **Code blocks** start with the file name (`# cafe/search.py`) for the file tab, ≤ 25 lines, type
  hints, standard library only. Output blocks are real output from a run. Timings appear only where
  speed is the point (`pop(0)` vs `deque`, a bad `__hash__`) and say "on one machine; yours will
  differ"; everywhere else, cost is shown by **counting steps**, which gives the same numbers every run.

---

## 2. Kinds

The shell requires exactly `concept`, `task`, `build`, `troubleshoot`; labels are per course:
Concept · **Hands-on** (`task`, needs `## Try it`: an algorithm or data structure built and run) ·
Project (`build`) · Fix it (`troubleshoot`: *What you see / Why it happens / How to fix it / Recap*).

---

## 3. The running example: Corner Café

The same café as the other revamped courses (Python, Design Patterns, Docker…). Every algorithm solves
a real café problem: searching the menu and the day's orders, the barista's queue, price lookups, the
kitchen's priority queue, the delivery map (BFS, Dijkstra, spanning trees between branches), catering
prep order (topological sort), making change at the till (greedy vs dynamic programming), booking the
back room (interval scheduling), fuzzy menu search ("capucino" → edit distance), kiosk autocomplete
(tries). The code grows across three projects: the order counter (7.4) → the kitchen queue (15.1) →
the delivery planner (24.3). Plain numbers are used where a café story would be forced (N-Queens, the
comparison-sort lower bound).

The Coding Problems course (`/coding-problems/`) is linked from 3.3, 24.2 and the *Try it* sections
that match a problem there; this course teaches the ideas, that one drills them.

---

## 4. Outline: 3 tracks, 24 chapters, 73 lessons

"From" = bites whose content moves in (121 bites, each once). Lessons whose old React lesson maps to
them one-to-one take its slug (9 old URLs open the new lesson directly); final slugs fixed at step 1
and checked by `build.py`.

### Track 1: Foundations (beginner)
*What an algorithm is, how to measure its cost, and the structures every program leans on: lists, linked lists, stacks, queues, hash tables and recursion.*

| # | Lesson | Kind | Content | From |
|---|---|---|---|---|
| **1** | **Algorithms** | | | |
| 1.1 | Algorithms | Concept | Corner Café's "is oat milk on the menu?" check as an algorithm: exact steps that always finish; problem vs instance; input and output; writing steps as plain words, pseudocode and Python; Euclid's GCD as the oldest example. | what-is-an-algorithm, problems-and-instances, pseudocode-and-specification |
| 1.2 | Correctness | Concept | How to know an algorithm is right: preconditions and what happens when they're broken; a loop invariant (true before, kept by every pass, useful at the end) traced on "find the cheapest item"; testing against a slow, obvious version on random inputs. | correctness-and-loop-invariants, loop-invariant-in-action, guarding-preconditions |
| **2** | **Running time** | | | |
| 2.1 | Counting steps | Concept | Why a stopwatch misleads; counting the comparisons linear search makes on the day's orders as the list grows (real counts from a run); best, worst and average case. | linear-search-and-sentinel-search |
| 2.2 | Big-O notation | Concept | Keep the fastest-growing term, drop the constants; the formal "c and n₀" definition in plain text; O as an upper bound, Ω and Θ in one short section; why O(n) is not "slow". | asymptotic-notation-big-o, omega-and-theta-notation |
| 2.3 | Growth rates | Concept | O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), O(n!) with step counts for n = 10, 1,000 and 1,000,000; a rough guide to how big n can get; memory use (extra space, in place). | common-complexity-classes, space-complexity-and-auxiliary-memory |
| **3** | **Arrays** | | | |
| 3.1 | Arrays | Hands-on | The day's orders in a Python list: one block of memory holding references, so indexing is O(1); inserting or deleting in the middle shifts everything after it; slices copy; a cost table for list operations. | contiguous-memory-and-indexing, array-insertion-and-deletion-costs, list-slicing-and-copy-overheads |
| 3.2 | Dynamic arrays | Hands-on | How a list grows when it is full (watch sys.getsizeof jump); why append is O(1) amortized; building lists with append, comprehensions and [0] * n, and the [[0] * n] * m trap. | dynamic-array-geometric-growth, amortized-analysis-fundamentals, preallocating-and-building-arrays |
| 3.3 | Two pointers and sliding windows | Hands-on | Two drinks that use up a gift card exactly (sorted prices, one pointer at each end: O(n²) becomes O(n)); the busiest hour of sales with a window that slides instead of re-adding; links to the Coding Problems course. | *(new)* |
| **4** | **Linked lists** | | | |
| 4.1 | Linked lists | Hands-on | The kitchen's ticket rail as a chain of nodes (value + next); walking the chain; insert and delete at the front in O(1); why reaching item i is O(n); Python list vs linked list. | singly-linked-list-nodes, linked-list-insert-and-delete |
| 4.2 | Doubly linked lists | Hands-on | Links both ways so a ticket can leave from the middle in O(1); a sentinel node removes the empty-list special cases; collections.deque is built from linked blocks. | doubly-linked-lists, sentinel-nodes-for-edge-cases |
| 4.3 | A list that loses its tail | Fix it | Reversing the ticket rail leaves one ticket: next was overwritten before it was saved; the fix with three pointers (stepped diagram); the recursive version and its depth limit. | reversing-a-linked-list |
| **5** | **Stacks and queues** | | | |
| 5.1 | Stacks | Hands-on | Last in, first out: the kiosk's undo button with append and pop; checking the brackets in a promo rule such as (latte and (before 10 or member)). | lifo-stack-operations, balanced-brackets-with-stacks |
| 5.2 | Queues | Hands-on | First in, first out: orders waiting for the barista; collections.deque vs list.pop(0) measured on 100,000 orders; queue.Queue is for threads (one line). | fifo-queue-operations, collections-deque-vs-list-pop0 |
| 5.3 | Monotonic stacks | Hands-on | "How many days until sales beat today?" in O(n) instead of O(n²): a stack kept in order, traced step by step. | monotonic-stack-technique |
| **6** | **Hash tables** | | | |
| 6.1 | Hash tables | Hands-on | Price lookup by name in O(1) on average: hash → bucket; dict and set; what can be a key (hashable, __hash__ and __eq__ agree); Counter for best sellers. | hash-function-principles |
| 6.2 | Collisions | Hands-on | Two names, one bucket: chaining vs open addressing (a tiny table of each); load factor and resizing; what CPython's dict does (open addressing, grows at 2/3 full, keeps insertion order). | collision-resolution-by-chaining, open-addressing-and-probing, load-factor-and-dynamic-rehashing |
| 6.3 | A dictionary that got slow | Fix it | Loyalty-card lookups crawl: a __hash__ that returns one value (measured); hash flooding and randomized string hashing (SipHash-1-3, PYTHONHASHSEED); a key that changes after it was stored. | hash-table-worst-case-pitfalls |
| **7** | **Recursion** | | | |
| 7.1 | Recursion | Hands-on | Total price of a nested menu (categories inside categories): base case and recursive case; trusting the recursive call. | anatomy-of-a-recursive-function |
| 7.2 | The call stack | Concept | Each call gets a frame: a stepped diagram of total() going down and coming back; RecursionError at the default limit of 1,000; why raising the limit can crash Python. | call-stack-and-activation-frames, recursion-depth-limits-in-python |
| 7.3 | Recursion and loops | Hands-on | Python has no tail-call optimization; turning recursion into a loop, and into a loop with an explicit stack (the nested menu again); when recursion is still clearer. | tail-recursion-and-iteration |
| 7.4 | Project: the order counter | Project | Orders join a queue, are looked up by number in a dict, the last action is undone with a stack, a nested menu is priced recursively; a test counts steps to show dict lookups stay flat while list search grows. | *(new)* |

### Track 2: Searching, sorting and trees (intermediate)
*Finding things fast, putting things in order, and the tree-shaped structures that keep data sorted while it changes.*

| # | Lesson | Kind | Content | From |
|---|---|---|---|---|
| **8** | **Binary search** | | | |
| 8.1 | Binary search | Hands-on | Finding a price among 1,000 sorted ones by halving: low, high, mid and the invariant; O(log n) (10 steps for 1,000, 20 for 1,000,000); an array strip for each step. | binary-search-algorithm |
| 8.2 | A binary search that never ends | Fix it | low = mid loops forever; < vs <= misses the last item; the fix: pick one invariant and keep it; test every position and every gap. | binary-search-off-by-one-traps |
| 8.3 | The bisect module | Hands-on | bisect_left vs bisect_right (the first order at or after 10:00), insort to keep a list sorted (and its O(n) insert), the key= parameter. | python-bisect-module |
| 8.4 | Binary search on answers | Hands-on | The fewest baristas who finish the morning rush by 9:00: search the answer and test "is k enough?"; when it works (the yes/no flips only once). | binary-search-on-answer-spaces |
| **9** | **Sorting** | | | |
| 9.1 | Sorting in Python | Hands-on | sorted() vs list.sort(); key= and reverse=; sorting by several fields; stability (by time, then by status); in place vs a new list. | sorting-stability-explained, in-place-sorting-trade-offs |
| 9.2 | Simple sorts | Hands-on | Selection sort (fewest swaps), bubble sort (and why nobody uses it), insertion sort (fast on nearly sorted data, used inside real sorts); O(n²) shown by counting comparisons. | bubble-sort-mechanics, selection-sort-and-write-minimization, insertion-sort-and-online-processing |
| 9.3 | Merge sort | Hands-on | Merging two branches' sorted sales lists in O(n); divide and conquer; O(n log n) from the recursion tree; stable; the extra O(n) memory. | divide-and-conquer-paradigm, merge-step-mechanics, merge-sort-implementation, merge-sort-space-trade-off |
| 9.4 | Recurrences | Concept | Running time written as T(n) = 2T(n/2) + n; solving it with a recursion tree; the master theorem's three cases in plain words (leaves win, levels tie, root wins) and when it doesn't apply. | divide-and-conquer-recurrence, master-theorem-for-divide-and-conquer |
| **10** | **Quicksort** | | | |
| 10.1 | Quicksort | Hands-on | Partition around a pivot (Lomuto), recurse on both sides, sort in place; O(n log n) on average; traced with an array strip. | quicksort-recursion-and-base-cases, lomuto-partition-scheme |
| 10.2 | A quicksort that slows to a crawl | Fix it | Already sorted orders make it O(n²) and hit the recursion limit; fixes: a random pivot, Hoare's partition, three-way partition for many equal keys, recursing on the smaller side first. | quicksort-worst-case-mitigation, hoare-partition-scheme |
| 10.3 | Quickselect | Hands-on | The median order value without sorting everything: partition and keep one side, O(n) on average; statistics.median and heapq.nsmallest for everyday use. | quickselect-kth-smallest-element |
| **11** | **Sorting without comparisons** | | | |
| 11.1 | Counting sort | Hands-on | Why sorts that compare can't beat n log n (the decision tree, in plain words); sorting orders by table number 1–20 by counting; O(n + k); the stable version. | comparison-sort-lower-bound, counting-sort-algorithm |
| 11.2 | Radix sort and bucket sort | Hands-on | Six-digit receipt numbers sorted digit by digit (LSD radix sort); bucket sort for evenly spread values; choosing a sort, and what Python's own sort does. | radix-sort-lsd-and-msd, bucket-sort-distribution, when-to-use-non-comparison-sorts |
| **12** | **Heaps** | | | |
| 12.1 | Binary heaps | Hands-on | The order with the earliest pickup time always on top: the heap property; a complete tree stored in a list (children at 2i + 1 and 2i + 2); tree drawing ↔ list. | binary-heap-properties, array-representation-of-heaps |
| 12.2 | Heap operations | Hands-on | Push (sift up) and pop (sift down) in O(log n), each with a stepped diagram; building a heap from a list in O(n), not O(n log n). | sift-up-and-sift-down, linear-time-build-heap |
| 12.3 | Priority queues | Hands-on | heapq for the kitchen's next order (tuples and tie-breakers); top 3 best sellers with nlargest; heapq.merge; the max-heap functions added in Python 3.14; heapsort in five lines. | heapsort-and-heapq-module |
| **13** | **Binary search trees** | | | |
| 13.1 | Trees | Concept | Root, parent, child, leaf, height, depth; binary trees; preorder, inorder, postorder and level-order walks (the nested menu, then a binary tree). | tree-traversal-orders |
| 13.2 | Binary search trees | Hands-on | A menu kept sorted while items are added: smaller left, larger right; search and insert in O(height); an inorder walk gives sorted order; "items from €3 to €5". | binary-search-tree-property, bst-search-and-insertion |
| 13.3 | Deleting from a binary search tree | Hands-on | Removing a menu item: a leaf, a node with one child, a node with two children (the successor), each with a tree diagram. | bst-node-deletion |
| 13.4 | A tree that turned into a list | Fix it | Items added in alphabetical order give height n and O(n) searches (measured); fixes: shuffle, rebuild a balanced tree from a sorted list, or a self-balancing tree (next chapter). | bst-degeneration-to-linked-list |
| **14** | **Balanced trees** | | | |
| 14.1 | Tree rotations | Hands-on | Left and right rotations change the shape but keep the sorted order; double rotations; before/after diagrams. | tree-rotations-single-and-double |
| 14.2 | AVL trees | Hands-on | The two sides' heights differ by at most 1; balance factors; the four cases (LL, RR, LR, RL) fixed by rotations; height stays about 1.44 log₂ n at most. | avl-tree-balance-factor, avl-rebalancing-four-cases |
| 14.3 | Red-black trees | Concept | The rules and what they guarantee (height ≤ 2 log₂(n + 1)); AVL vs red-black; where each is used; Python has no built-in sorted map (bisect on a list, or the third-party sortedcontainers). | red-black-tree-invariants, avl-vs-red-black-trees |
| **15** | **Searching and sorting project** | | | |
| 15.1 | Project: the kitchen queue | Project | Orders arrive with pickup times; a heap picks the next one to make; a sorted menu answers price-range questions with bisect; the end-of-day report sorts by several keys; top sellers with heapq; every part tested against a brute-force version on random orders. | *(new)* |

### Track 3: Graphs and algorithm design (advanced)
*Maps and networks as graphs, the big design techniques (greedy, dynamic programming, backtracking), searching text, and what to do when no fast algorithm exists.*

| # | Lesson | Kind | Content | From |
|---|---|---|---|---|
| **16** | **Graphs** | | | |
| 16.1 | Graphs | Hands-on | The café's delivery area as a graph: vertices, edges, directed, weighted; adjacency list (a dict of lists) vs adjacency matrix, with their memory and speed costs. | adjacency-matrix-vs-adjacency-list |
| 16.2 | Breadth-first search | Hands-on | Visiting the map level by level with a deque; the fewest streets from the café to every customer; rebuilding the route from parent links. | breadth-first-search-bfs, unweighted-shortest-paths-with-bfs |
| 16.3 | Depth-first search | Hands-on | Going as deep as possible, with recursion or a stack; the connected parts of the map; finding a cycle. | depth-first-search-dfs, cycle-detection-and-connectivity |
| 16.4 | Topological sort | Hands-on | A catering order's prep steps (grind before brew, bake before slice): an order that respects every arrow; Kahn's algorithm; a cycle means no valid order; graphlib.TopologicalSorter. | *(new)* |
| **17** | **Shortest paths** | | | |
| 17.1 | Dijkstra's algorithm | Hands-on | The fastest bike route to each customer, with minutes on every street: relaxation; Dijkstra with heapq (skipping stale entries); O((V + E) log V). | single-source-shortest-paths-problem, dijkstras-algorithm-with-min-heap |
| 17.2 | Bellman–Ford | Hands-on | Why Dijkstra gives a wrong answer once an edge is negative (traced); Bellman–Ford relaxes every edge V − 1 times, O(VE); a round that still improves means a negative cycle. | why-dijkstra-fails-on-negative-weights, bellman-ford-algorithm, negative-cycle-detection |
| **18** | **Spanning trees** | | | |
| 18.1 | Union-find | Hands-on | Which branches are already linked? Disjoint sets with find and union; union by size and path compression; near-constant time (the inverse Ackermann function in one sentence); spotting a cycle. | disjoint-set-union-find-structure, union-by-rank-and-size, find-with-path-compression, inverse-ackermann-complexity, cycle-detection-with-union-find |
| 18.2 | Minimum spanning trees | Hands-on | Linking five café branches with the least cable: spanning trees and the cut property; Kruskal's algorithm with sorting and union-find. | minimum-spanning-tree-properties, kruskals-algorithm-with-union-find |
| 18.3 | Prim's algorithm | Hands-on | Growing one tree from a branch with a heap; Kruskal vs Prim (sparse vs dense graphs); a minimum spanning tree is not a shortest-path tree (example). | prims-algorithm-vertex-expansion, kruskal-vs-prim-comparison, mst-vs-shortest-paths-differences |
| **19** | **Greedy algorithms** | | | |
| 19.1 | Greedy algorithms | Concept | Take the best-looking choice and never look back: making change with euro coins; the greedy-choice property and an exchange argument in plain words; the fractional knapsack (filling a bag of beans by value per gram). | greedy-choice-property, fractional-knapsack-greedy |
| 19.2 | Interval scheduling | Hands-on | Booking the most events in the café's back room: sort by end time and take what fits; why "shortest first" and "earliest start" fail (counterexamples). | activity-selection-problem |
| 19.3 | Huffman coding | Hands-on | Shorter codes for common characters in the order log; building the tree with a heap; prefix-free codes; the saving against 8 bits per character. | huffman-coding-compression |
| 19.4 | Change that isn't the fewest coins | Fix it | With coins 1, 3 and 4, greedy pays 6 as 4 + 1 + 1 instead of 3 + 3; why the greedy choice breaks here; fixes: prove the greedy choice first, or use dynamic programming (next chapter). | when-greedy-fails-vs-dp |
| **20** | **Dynamic programming** | | | |
| 20.1 | Dynamic programming | Concept | Fewest coins tried recursively asks the same small questions again and again (count the calls); overlapping subproblems and optimal substructure; memoization with a dict and with functools.cache. | overlapping-subproblems, optimal-substructure-explained, memoization-top-down-dp |
| 20.2 | Tabulation | Hands-on | Filling a table from small amounts up: fewest coins bottom-up; rebuilding which coins were used; memoization vs tabulation. | tabulation-bottom-up-dp, coin-change-fewest-coins, reconstructing-dp-solutions |
| 20.3 | The 0/1 knapsack | Hands-on | Choosing catering items for the most value within a budget, each item at most once: the 2-D table, then a single row; why greedy fails here but works for the fractional version. | knapsack-0-1-state-and-space-optimization |
| **21** | **Dynamic programming on sequences** | | | |
| 21.1 | Longest common subsequence | Hands-on | What two customers' order histories share, in order: the grid, filling it, rebuilding the subsequence; O(mn). | longest-common-subsequence-lcs |
| 21.2 | Edit distance | Hands-on | "capucino" → "cappuccino": the fewest inserts, deletes and replacements; the grid; suggesting the menu item a customer meant. | edit-distance-levenshtein |
| 21.3 | Longest increasing subsequence | Hands-on | The longest run of days with rising sales (days may be skipped): an O(n²) table, then O(n log n) with bisect. | longest-increasing-subsequence-lis |
| **22** | **Backtracking** | | | |
| 22.1 | Backtracking | Hands-on | Every combination of extras within €2: choose, explore, un-choose; the state-space tree; the bug when the un-choose step is missing; subsets and itertools.combinations. | backtracking-search-state-space, state-restoration-the-unchoose-step, generate-subsets-and-combinations |
| 22.2 | Permutations and pruning | Hands-on | Every seating order for four guests; itertools.permutations; cutting dead ends early, shown on N-Queens (boards checked with and without pruning). | generate-permutations, n-queens-placement-and-pruning |
| **23** | **Strings** | | | |
| 23.1 | String matching | Hands-on | Finding "oat milk" in order notes: the naive scan and its O(nm) worst case; Python's in and str.find for everyday use. | naive-string-matching-scan |
| 23.2 | Knuth–Morris–Pratt | Hands-on | Never re-reading the text: the prefix function (π array) built and traced, then the O(n + m) search. | kmp-prefix-function-pi-array, kmp-search-linear-time-matching |
| 23.3 | Rabin–Karp | Hands-on | A rolling hash slides along the text; checking real matches after a hash hit; many patterns at once; which string algorithm to use when. | rabin-karp-rolling-hash, string-matching-algorithm-selection |
| 23.4 | Tries | Hands-on | Kiosk autocomplete (typing "la" lists latte and lavender tea): a tree of letters built from dicts; insert, look up, list by prefix; vs sorting plus bisect. | *(new)* |
| **24** | **Hard problems and practice** | | | |
| 24.1 | Hard problems | Concept | The shortest round through every delivery (travelling salesperson): n! routes outgrow any computer; P, NP and NP-complete in plain words; what people do instead (heuristics such as nearest neighbour, approximation, exact search on small inputs). | *(new)* |
| 24.2 | Solving a new problem | Concept | A method: restate, small examples, brute force first, find the slow part, pick a structure or technique; a "clue → technique" table across the course; practice with the Coding Problems course. | *(new)* |
| 24.3 | Project: the delivery planner | Project | Bike times between customers (Dijkstra), the catering prep order (topological sort), which orders fit the delivery bag (knapsack), a delivery round (brute force for 7 stops vs nearest neighbour); tests for each part. | *(new)* |

**Totals:** Track 1 = ch 1–7, 21 lessons (36 bites) · Track 2 = ch 8–15, 24 lessons (40 bites) ·
Track 3 = ch 16–24, 28 lessons (45 bites) → **24 chapters, 73 lessons, 121 bites**, about 10 hours
with the Try-it parts. Kinds: 51 Hands-on, 13 Concept, 6 Fix it, 3 Project. Eight lessons have no bite
behind them: 3.3 two pointers and sliding windows, 16.4 topological sort and 23.4 tries (gaps in the
old course), 24.1 hard problems and 24.2 solving a new problem, and the three projects.

**Order fixes:** union-find (18.1) now comes before Kruskal (18.2); recurrences (9.4) come right after
merge sort; amortized analysis lives in dynamic arrays (3.2); greedy (ch 19) comes before dynamic
programming (ch 20), and the Fix-it 19.4 (greedy change with coins 1, 3, 4) leads straight into it;
every structure an algorithm needs is taught before it (heaps before Dijkstra, Prim and Huffman;
`bisect` before the O(n log n) longest increasing subsequence; deque before BFS).

### 4.1 Old React lessons → new (`content/legacy.json`)

| Old | Slug | → New |
|---|---|---|
| L1 | algorithmic-thinking-and-correctness | 1.1, 1.2 |
| L2 | big-o-and-complexity-analysis | 2.1–2.3, 3.2 |
| L3 | arrays-and-dynamic-arrays | 3.1, 3.2 |
| L4 | linked-lists (same slug) | 4.1–4.3 |
| L5 | stacks-and-queues | 5.1–5.3 |
| L6 | hash-tables (same slug) | 6.1–6.3 |
| L7 | recursion-and-the-call-stack | 7.1–7.3, 9.4 |
| L8 | elementary-sorting | 9.1, 9.2 |
| L9 | linear-and-binary-search | 2.1, 8.1–8.4 |
| L10 | divide-and-conquer-merge-sort | 9.3, 9.4 |
| L11 | quicksort (same slug) | 10.1–10.3 |
| L12 | heaps-and-heapsort | 12.1–12.3 |
| L13 | binary-search-trees (same slug) | 13.1–13.4 |
| L14 | balanced-trees | 14.1–14.3 |
| L15 | graph-representations-and-traversal | 16.1–16.3 |
| L16 | non-comparison-sorting | 11.1, 11.2 |
| L17 | dynamic-programming-foundations | 20.1–20.3 |
| L18 | dynamic-programming-classic-problems | 20.2, 21.1–21.3 |
| L19 | greedy-algorithms (same slug) | 19.1–19.4 |
| L20 | shortest-paths | 17.1, 17.2 |
| L21 | minimum-spanning-trees (same slug) | 18.2, 18.3 |
| L22 | union-find (same slug) | 18.1 |
| L23 | backtracking (same slug) | 22.1, 22.2 |
| L24 | string-matching (same slug) | 23.1–23.3 |

9 old slugs equal a new lesson slug and open it directly; 15 go to `/lessons?from=`, whose banner lists
the replacement lessons. No bite alias equals a legacy slug (shell validator rule V7).

---

## 5. How facts and code are checked (no-hallucination contract)

**Code:** a scratch harness in the session scratchpad. `extract.py <lesson.md>` pulls the `# path`
blocks of a lesson into a folder (joining `(continued)` blocks), runs them with **CPython 3.15.2**
(latest; download with `uv python install 3.15` at step 0) and **3.14.10** (installed; same version as
the Python course), and compares every `text` output block after a code block with the real output.
Type hints are checked with `mypy --strict` (scratch venv). Each algorithm is also tested against a
brute-force version or the standard library (`sorted`, `bisect`, `heapq`, `itertools`) on a few
thousand seeded random inputs; the lesson shows a short version of that test where testing is the
point (1.2, the projects). Step counts and diagram states are printed by the same code, so the
pictures match the program.

**Sources (primary first):** docs.python.org (library reference, *What's New* 3.9–3.15,
`Objects/listsort.txt` and the CPython source for implementation details, which are labelled
"CPython detail"); CLRS 4th ed. (MIT Press, 2022) for definitions and bounds; Sedgewick & Wayne
*Algorithms* 4th ed.; Skiena *The Algorithm Design Manual* 3rd ed.; Knuth *TAOCP* for the definition
of an algorithm; the original papers for names and dates (Dijkstra 1959, Huffman 1952, Knuth–Morris–
Pratt 1977, Karp–Rabin 1987, Adelson-Velsky and Landis 1962, Cook 1971, Karp 1972). A claim that can't
be checked is left out.

**Checked while planning (CPython 3.14.10):** `sys.hash_info.algorithm == "siphash13"`; public
max-heap functions in `heapq`; `sys.getrecursionlimit() == 1000`; list capacity steps
1, 5, 9, 17, 25, 33, 41, 53, 65…; CPython 3.15.2 is available from `uv`.

**Facts to check at step 0** (or in the chapter that uses them): what `list.sort()` is today
(Timsort, and the merge-policy change in 3.11 if confirmed); sort stability guarantee; `bisect` `key=`
(3.10); `heapq` max-heap functions (3.14) and anything new in 3.15; `functools.cache` (3.9);
`graphlib` (3.9); `deque` built from a doubly linked list of blocks; dict growth at 2/3 full and
insertion order (3.7 language guarantee); the 3.12+ change that stops pure-Python recursion from using
the C stack (and what it means for `setrecursionlimit`); string hashing and `PYTHONHASHSEED`; what
`str.find`/`in` uses (state it only if the source confirms it). Algorithm facts: Knuth's five
properties; the comparison-sort lower bound; master theorem statement and the regularity condition;
build-heap O(n); quickselect expected O(n); union-find with both tricks O(α(n)) amortized; Dijkstra
O((V + E) log V) with a binary heap; Bellman–Ford V − 1 rounds; AVL height bound ≈ 1.44 log₂ n;
red-black height ≤ 2 log₂(n + 1); euro coins are canonical for greedy change; P vs NP still open.

**Checks per lesson:** `npm run validate -- ../algorithms-revamp --strict` (from the private shell
worktree) and no sideways scroll at 375 px (iframe check helper, redefined after each dev-server
restart). Old quiz questions are a starting pool only; each kept one is re-checked against the new
text, single-choice answers spread over a–d (the shell doesn't shuffle them). A "where volatile facts
live" table goes into the authoring prompt.

---

## 6. Steps (⏸ = stop for your review)

| Step | What | Result |
|---|---|---|
| 0 | `git -C algorithms worktree add ../algorithms-revamp -b revamp/topics origin/main` (`a8b1636`); move this plan to `revamp/PLAN.md`; `uv python install 3.15` + scratch venv with `mypy`; harness (`extract.py`, step-count helpers); copy `strip.py` and write `graph.py`, `bintree.py` in `revamp/tools/`; private shell worktree `course-shell-alg` (detached at shell `origin/main` `e506585`, `node_modules` = junction to `course-shell/node_modules`); launch entry `algorithms-revamp-dev` on port **4216** (free); check step-0 facts. | Clean worktree, tools ready |
| 1 ⏸ | `course.json` → `format: "guided"`, 3 tracks, 4 kinds (labels §2), brand indigo `#4f46e5` kept, `codeLanguages` python/bash/json/text; `revamp/outline.json` (from the planning script) + `revamp/build.py` (adapted from `design-patterns-revamp/revamp/build.py`) → `content/topics.json`, `content/legacy.json`, `revamp/OUTLINE.md` (+ quiz and glossary from `revamp/quiz/`, `revamp/glossary/`); bites removed (stay in git history, titles in `revamp/old/bites.json`), old 146 questions in `revamp/old/old-questions.json`. | You approve the outline |
| 2 ⏸ | **Two samples:** 2.2 *Big-O notation* (a concept lesson with math in plain text and a step-count table) and 8.1 *Binary search* (the first algorithm lesson, template for the rest: array strips, run code and output, cost, Try it). Check the indigo key-idea highlight and the SVG cards in both themes and at 375 px. | You approve tone, length, visuals, code |
| 3 | Track 1 (ch 1–7, 21 lessons) with quiz + glossary per chapter; one commit per chapter. | 21 lessons |
| 4 ⏸ | Check-in after Track 1. | Feedback applied |
| 5 | Track 2 (ch 8–15), short check-in, then Track 3 (ch 16–24); one commit per chapter. | 52 more lessons |
| 6 | Home copy (badge, headline without "bites", featured lesson + run snippet ≤ 8 lines, quiz preview), README, guided authoring prompt replacing both React-era prompts. | `validate --strict` passes |
| 7 ⏸ | Full check: every page at 375 px; all 121 bite URLs and 24 React URLs (+ `/quiz`) land right; bite progress (`algorithms-learning-progress-v2`) and old React progress (`algorithms-learning-progress`) carried over. | Ready to publish |
| 8 ⏸ | Publish: push `revamp/topics` to `origin/main` (fast-forward), check live with curl; portal card (73 lessons, ~10 h, new description) via a temporary worktree of the portal repo (root `index.html` is deleted locally); fast-forward local `algorithms/`; remove launch entry, `course-shell-alg` (unlink the junction first), scratch. | Live |

No course-shell change is needed (guided format, glossary, aliases, legacy redirects, stepped diagrams,
file tabs for `.py` paths and images are all on shell `main`).

---

## 7. Decisions

Decided by you (2026-12-07): math in **plain text** (no shell change) · **73 lessons** · **script-made
SVG diagrams** (array strips, graphs, binary trees) · code run on **CPython 3.14 and 3.15**.

Defaults I picked (say if you want otherwise): Corner Café as the running example; `task` labelled
"Hands-on"; standard library only in lessons; greedy before dynamic programming; samples 2.2 and 8.1;
brand indigo kept; links to the Coding Problems course rather than repeating its problems.

---

## Verification

- Every lesson: code extracted and run on CPython 3.15.2 and 3.14.10, `mypy --strict` clean, output
  blocks match the run, each algorithm cross-checked against a brute-force or standard-library version;
  `validate --strict` passes; 375 px check on the dev server (`algorithms-revamp-dev`, port 4216).
- Before publishing: 121 bite URLs, 24 React URLs and their `/quiz` URLs redirect correctly; progress
  migration from bites and from the React app checked in the browser.
- After publishing: live manifest has 73 lessons and ~250 questions; deep links and one old slug
  checked with curl.

---

## Status

- **2026-12-07: plan approved** ("approve, start for all track": write all three tracks without the
  outline, sample and track check-ins; stop before publishing). Your four choices: all the
  recommended options.
- **Step 0 done:** worktree `algorithms-revamp` (branch `revamp/topics` from `a8b1636`); CPython
  3.15.2 installed with `uv python install 3.15 --native-tls` (plain `uv` fails on this network's TLS
  certificate); scratch venv with mypy 2.4.1; private shell worktree `course-shell-alg` (detached
  `e506585`, `node_modules` is a junction to `course-shell/node_modules`: unlink it first when
  removing); launch entry `algorithms-revamp-dev` (4216). Tools in `revamp/tools/`: `strip.py`
  (copied from Coding Problems, alt-text guard added), `graph.py`, `bintree.py`, and `check.py` (runs
  each lesson's code on every interpreter given, compares output blocks, runs REPL blocks as doctests,
  `mypy --strict`, repeats runs with a second `PYTHONHASHSEED`).
- **Step 1 done:** guided `course.json` (3 tracks, kinds Concept / Hands-on / Project / Fix it, brand
  indigo kept); `revamp/outline.json` → `python revamp/build.py` → `content/topics.json`,
  `content/legacy.json`, `revamp/OUTLINE.md`. The 121 bites are removed (titles in
  `revamp/old/bites.json`, files in git history); the 146 old questions are in
  `revamp/old/old-questions.json`. Two lessons keep their bite's slug (`what-is-an-algorithm`,
  `doubly-linked-lists`); the other 119 bites are aliases.
- **Track 1 written (2026-12-07):** chapters 1–7, 21 lessons, 96 questions, one commit per chapter.
  Every code block runs on 3.14.10 and 3.15.2 with `mypy --strict`; every page checked at 375px.
  `check.py` gained two rules on the way: files written by the lessons in `requires:` are borrowed
  (so 4.3 imports 4.1's `rail.py`), and mypy checks the script being run rather than every file
  written so far (a class finished by a later `(continued)` block no longer fails early). Facts
  measured for the text: `list.pop(0)` on 100,000 items ≈ 250× slower than `deque.popleft()`; dict
  grows when adding keys 6, 11, 22, 43, 86; 3.14+ unhashable message "cannot use 'list' as a dict
  key (unhashable type: 'list')"; deep recursion through C code raises "RecursionError: Stack
  overflow" on 3.14+ instead of crashing; pure-Python recursion 200,000 deep works with a raised
  limit.
- **Track 2 written (2026-12-07):** chapters 8–15, 24 lessons, 103 questions (199 in all), one commit
  per chapter. Diagram helpers gained a `label` separate from the key (`graph.py`), `sub_below`
  (`bintree.py`) and a black tone (`strip.py`). Facts measured for the text (3.15.2, 3.14.10 similar):
  comparisons on 1,000 shuffled items: Lomuto quicksort 10,825, merge sort 8,716, insertion sort
  243,835; Lomuto quicksort on 2,000 sorted items raises RecursionError; quickselect vs `sorted()` for
  the median of 1,000,001 values 0.154 s vs 0.256 s; counting sort beats `sorted()` on table numbers
  1–20 (0.023 s vs 0.049 s for a million) but pure-Python radix sort loses (0.43 s vs 0.12 s);
  `build_heap` ≈ 1 swap per item vs ≈ 18 for pushing a million descending items; a plain search
  tree from 2,000 sorted prices has height 1,999 (searches 30–50× slower, recursive walk raises
  RecursionError) while an AVL tree has height 10 (16 for 100,000); heap vs list scan for 5,000
  orders 0.002 s vs 0.75 s (≈ 12 s for 20,000). `heapq` has public `_max` functions from 3.14.
- **Track 3 written (2026-12-07):** chapters 16–24, 28 lessons, 121 questions (320 in all, 73
  lessons), one commit per chapter (`bed3dbf` … `dc0e837`). Every code block runs on 3.14.10 and
  3.15.2 with `mypy --strict`; every page checked at 375px. A random test in the delivery planner
  caught that `delivery_map.build()` keeps only the last street between two places, which the
  lesson now explains. Facts measured for the text (3.15.2; 3.14.10 slower but the same shape):
  adjacency list 0.7 MB vs matrix 32.1 MB; union-find for 5,000 shops 0.002 s vs naive 0.37 s;
  plain recursion for fewest tokens of 30 makes 2,550,408 calls, memoized 86; LIS on 5,000 days
  0.34 s (O(n²)) vs 0.0004 s (bisect); ten queens: 3,628,800 boards in 1.75 s vs 348,150 squares
  in 0.13 s with pruning; naive matching on 100,000 a's with a 500-letter pattern 0.97 s vs KMP
  0.0053 s vs `str.find` 0.0002 s; brute-force rounds 7–10 stops 0.01 / 0.05 / 0.47 / 4.99 s;
  voucher pair on 5,000 orders 0.25 s vs 0.0004 s. Euro coins pass the greedy check up to 10 euros;
  tokens 1, 3, 4 fail at 6 and 1, 5, 10, 20, 25 at 40.
- **Step 6 done (2026-12-08):** home copy in `course.json` (`64ba8df`: featured lesson
  `binary-search` with an 8-line snippet, quiz preview on interval scheduling, new description); README
  and `prompts/algorithms-authoring-prompt.md` rewritten for the guided course, the React-era study
  pathway prompt and the two `tsconfig.*.tsbuildinfo` files removed (`b9234d1`). `validate --strict`
  passes (73 lessons, 320 questions, 24 legacy entries).
- **Step 7 done (2026-12-08):** all 73 lessons plus home, `/lessons`, `/quiz` and `/dashboard` checked
  at 375 px with no sideways scroll. All 121 old bite slugs are a current slug (2) or an alias (119),
  checked offline against `origin/main`; `/lesson/activity-selection-problem` lands on
  `/lesson/interval-scheduling`. React URLs go to `/lessons?from=<slug>` (or straight to the lesson
  when the slug is still in use: `backtracking`, `string-matching`); `/lesson/<react-slug>/quiz` goes
  to `/quiz?topic=…`. All 24 legacy entries list only current slugs. Progress migration checked in the
  browser: bite progress under old slugs moves to the new lessons (learned and bookmarks), React
  progress (`lesson-01`, `lesson-02` done, `lesson-04` bookmarked) becomes 5 learned lessons and 3
  bookmarks, and nothing points at an unknown slug. `/glossary` has no route in the shell and falls
  back to home, as in the other courses.
- **Step 8 done: published 2026-12-08** ("Yes, publish"): `revamp/topics` pushed to `origin/main`
  (`a8b1636..e33a005`, fast-forward), deploy run 48055387523 succeeded. Live manifest: 3 tracks, 24
  topics, 73 lessons, 24 legacy entries; the quiz page says 320 questions; images load;
  `/lesson/activity-selection-problem` lands on `/lesson/interval-scheduling`. Portal card `2a98131`
  (73 lessons, 10 h, Beginner, new description), live. Local `algorithms/` fast-forwarded. Removed
  the `course-shell-alg` worktree (junction unlinked first) and the `algorithms-revamp-dev` launch
  entry; the `algorithms-revamp` worktree is kept.
