# Trees and graphs patterns and practice problems

Dec 20, 2026 · @Apoorv Agarwal

## How to use this sheet

Nine patterns cover almost every tree and graph question. Do the 13 problems marked **core** first, which fits the 10 hours planned for this topic, then the rest as time allows.

- **Size:** 28 problems in all. The core set is about 10 hours at 45 minutes each.
- **Order:** trees first (patterns 1 to 4), then graphs (patterns 5 to 8). Pattern 9 is extra.
- **Day 1:** Maximum Depth, Invert Binary Tree, Same Tree, Level Order Traversal, Diameter.
- **Day 2:** Validate BST, Kth Smallest in a BST, Number of Islands, Clone Graph, Rotting Oranges.
- **Day 3:** Course Schedule, Course Schedule II, Network Delay Time.
- **Before coding:** draw the tree or graph on paper and walk the first two steps by hand. Most mistakes here come from not picturing the structure.
- **Time cap:** 40 minutes a problem. If the approach is not working after 20, re-read that pattern’s section before looking at a solution.

## Recognising the pattern

The wording of a problem usually points to its pattern.

| Signal in the problem | Pattern |
| --- | --- |
| Depth, height, diameter, “are these two trees the same” | 1. Tree DFS, answer comes back up |
| Root-to-leaf path, path sum, a node judged against its ancestors | 2. Tree DFS, information passed down |
| Level, level order, right side view, minimum depth | 3. Tree BFS |
| The words “binary search tree”; kth smallest, closest value | 4. Binary search tree property |
| Connected, islands, regions, “can you reach”, clone | 5. Graph traversal with a visited set |
| Fewest steps, moves or minutes, where every step costs the same | 6. BFS for the shortest path |
| Prerequisites, dependencies, build order | 7. Topological sort |
| Cheapest or fastest route, where steps have different costs | 8. Dijkstra |
| Number of groups, or “does this edge close a cycle” | 9. Union-Find |

## 1. Tree DFS, answer comes back up

Every node asks its two children the same question, combines their answers with its own value, and passes the result up to its parent.

*Diagram: Each node asks its children, then passes its answer up (tree depth · answers passed up from 5 nodes)*

+ 1
+ returns 3, the depth of the tree
+ 2
+ 3
+ returns 1
+ 4
+ returns 1
+ 5
+ returns 1
+ What every node does · 1 + the larger answer · from its two children · An empty spot returns 0
+ 2 → 1
+ 3 → 1
+ 4 → 2: returns 2
+ 5 → 2

### Why it works

A tree is one node plus two smaller trees. If the function gives the right answer for the two smaller trees, one line makes it right for the whole tree. The smallest tree of all, an empty spot, is answered directly, so the chain always ends.

### When to use it

- The answer for a whole tree can be built from the answers for its left part and its right part: depth, height, diameter, or “are these two trees the same”.

Wording that points to it:

- “Return the **maximum depth** of the tree.”
- “The **diameter** is the length of the longest path between any two nodes.”
- “Check whether the two trees are **the same**.”
- “Is the tree **height-balanced**?”

### How to think about it

1. **Pretend the children have already answered.** You have the left answer and the right answer in hand.
2. **Decide what one node does with them.** For depth: 1 + the larger of the two.
3. **Decide what an empty spot returns.** For depth: 0.

Those three decisions are the whole function. You never trace the full tree in your head.

### Code

```python
def max_depth(node):
    if node is None:                  # an empty spot
        return 0
    left = max_depth(node.left)       # ask the left child
    right = max_depth(node.right)     # ask the right child
    return 1 + max(left, right)       # combine and pass up
```

### Step by step

`max_depth` on the tree in the picture. Each child is answered before its parent.

| Call on node | Left child answers | Right child answers | Returns |
| --- | --- | --- | --- |
| 4 | 0 (empty) | 0 (empty) | 1 + max(0, 0) = 1 |
| 5 | 0 (empty) | 0 (empty) | 1 |
| 2 | 1 (from node 4) | 1 (from node 5) | 1 + max(1, 1) = 2 |
| 3 | 0 (empty) | 0 (empty) | 1 |
| 1 | 2 (from node 2) | 1 (from node 3) | 1 + max(2, 1) = 3 |

The same three decisions for the other problems here:

| Problem | An empty spot returns | What one node does |
| --- | --- | --- |
| Maximum depth | 0 | 1 + the larger of left and right |
| Invert a tree | Nothing | Swaps its two children, then asks each child to do the same |
| Same tree | True when both spots are empty | Compares the two values, then the two left children, then the two right children |
| Diameter | Height 0 | Adds left height and right height, keeps the largest total seen, and passes its own height up |

**Diameter, written cleanly.** The helper returns one thing, the height, because that is what the parent needs. The diameter is recorded on the side in `best`.

```python
def diameter(root):
    best = 0

    def height(node):
        nonlocal best
        if node is None:                 # an empty spot
            return 0
        left = height(node.left)         # ask the left child
        right = height(node.right)       # ask the right child
        best = max(best, left + right)   # longest path that bends at this node
        return 1 + max(left, right)      # pass my height up

    height(root)
    return best
```

| Node | Left height | Right height | Path through it | `best` so far | Returns |
| --- | --- | --- | --- | --- | --- |
| 4 | 0 | 0 | 0 | 0 | 1 |
| 5 | 0 | 0 | 0 | 0 | 1 |
| 2 | 1 | 1 | 2 | 2 | 2 |
| 3 | 0 | 0 | 0 | 2 | 1 |
| 1 | 2 | 1 | 3 | 3 | 3 |

The answer is 3, the path 4, 2, 1, 3 in the picture above.

**Before writing any helper,** say in one sentence what it returns. Then write the three decisions as comments and fill in one line under each.

### Writing recursion cleanly

Write the code for one node only. Treat the two calls on the children as already working, and never follow them in your head.

```python
def solve(node):
    if node is None:            # 1. empty spot: the answer for nothing
        return ...
    left = solve(node.left)     # 2. trust: the left answer is correct
    right = solve(node.right)   # 3. trust: the right answer is correct
    return ...                  # 4. my job: combine left, right and node.val
```

Only lines 1 and 4 change from problem to problem:

| Problem | Line 1: an empty spot returns | Line 4: this node returns |
| --- | --- | --- |
| Depth | 0 | `1 + max(left, right)` |
| Number of nodes | 0 | `1 + left + right` |
| Sum of values | 0 | `node.val + left + right` |
| Largest value | Minus infinity | `max(node.val, left, right)` |

Code gets tangled when it handles cases the first line already covers. This version is correct but has three checks it does not need:

```python
def depth_tangled(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:     # not needed
        return 1
    if node.left is None:                            # not needed
        return 1 + depth_tangled(node.right)
    if node.right is None:                           # not needed
        return 1 + depth_tangled(node.left)
    return 1 + max(depth_tangled(node.left), depth_tangled(node.right))
```

A leaf has two empty children. Each returns 0, so the last line gives 1 + max(0, 0) = 1 with no special case.

- **Never check a child for `None` before calling.** Call it, and let line 1 handle the empty spot.
- **Never write a special case for a leaf.** A leaf is a node with two empty children.
- **Answers come up through `return`. Information goes down through parameters.** If a node needs something from above, such as an allowed range, add it as a parameter and pass a changed copy to each child.

**Choosing what an empty spot returns.** Pick the value that can never break your check and never changes your result.

| The function reports | An empty spot returns | Why |
| --- | --- | --- |
| A count or a sum | 0 | Adding 0 changes nothing |
| The largest value | Minus infinity | Every real value is larger |
| The smallest value | Plus infinity | Every real value is smaller |
| Smallest and largest together | Plus infinity, minus infinity | Used in Validate BST when each subtree reports its range upward |

Returning 0 for a smallest or largest value is the usual bug: 0 is a real number, so it gets compared with the node and fails the check.

### Watch out

- Without the empty-spot check the code crashes on `None.left`.
- For diameter, pass the height up to the parent, not the diameter.

### Problems

- [ ] **Maximum Depth of Binary Tree** (LC 104, easy, core): the base template
- [ ] **Invert Binary Tree** (LC 226, easy, core): swap the children, then recurse
- [ ] **Same Tree** (LC 100, easy, core): compare two nodes, then both pairs of children
- [ ] **Diameter of Binary Tree** (LC 543, easy, core): return height, track the best path
- [ ] **Balanced Binary Tree** (LC 110, easy): return height, or a marker when unbalanced
- [ ] **Lowest Common Ancestor of a Binary Tree** (LC 236, medium): return the node found in each subtree

## 2. Tree DFS, information passed down

Sometimes a node needs to know something about the nodes above it. Pass that down as an extra parameter, and change it a little for each child.

*Diagram: Each node passes an allowed range down to its children (validate BST · the allowed range passed down 5 nodes)*

+ 5
+ allowed: any value
+ 3
+ 8
+ allowed: above 5
+ 1
+ below 3
+ 4
+ between 3 and 5
+ What every node does · checks its own value, then narrows the range for each child
+ 5 → 3
+ 5 → 8
+ 3 → 1: allowed: below 5
+ 3 → 4

### Why it works

A child cannot see its ancestors, but its parent can hand it what it needs. Each node receives the limit set by everything above it, so one check at each node covers all of its ancestors at once.

### When to use it

- A node is judged against all its ancestors, not only its parent, as in “is this a valid BST”.
- The question follows a path from the root: a path sum, or the largest value seen on the way down.

Wording that points to it:

- “Determine whether it is a **valid binary search tree**.”
- “Is there a **root-to-leaf path** whose values add up to the target?”
- “A node is good if no node **on the path from the root** to it has a greater value.”

### How to think about it

1. **What does a node need from above?** An allowed range, a running sum, or the largest value so far.
2. **Make it a parameter,** and check the node against it.
3. **Pass a changed copy to each child.** Under node 5, the left child gets “below 5” and the right child gets “above 5”.

### Code

```python
def is_valid_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:                      # an empty spot breaks no rule
        return True
    if not (low < node.val < high):       # outside the range handed down from above
        return False
    return (is_valid_bst(node.left, low, node.val) and     # left side must stay below me
            is_valid_bst(node.right, node.val, high))      # right side must stay above me

def has_path_sum(node, target):
    if node is None:                      # no node, so no path
        return False
    target -= node.val                    # what the rest of the path still has to add up to
    if node.left is None and node.right is None:   # a leaf: the path ends here
        return target == 0
    return has_path_sum(node.left, target) or has_path_sum(node.right, target)
```

### Step by step

`is_valid_bst` on the tree in the picture.

| Call on node | Range it receives | Check | It passes down |
| --- | --- | --- | --- |
| 5 | any value | passes | “below 5” to the left, “above 5” to the right |
| 3 | below 5 | 3 is below 5: passes | “below 3” to the left, “between 3 and 5” to the right |
| 1 | below 3 | passes | nothing: both children are empty |
| 4 | between 3 and 5 | passes | nothing |
| 8 | above 5 | passes | nothing |

Every check passes, so the answer is True. If node 4 held a 6, its check “between 3 and 5” would fail, even though 6 is larger than its parent 3.

### Watch out

- Checking a BST node against its parent only, not against the whole range.
- Treating a node with one child as a leaf in path problems.

### Problems

- [ ] **Validate Binary Search Tree** (LC 98, medium, core): pass the allowed range down
- [ ] **Path Sum** (LC 112, easy): subtract on the way down, check at the leaf
- [ ] **Count Good Nodes in Binary Tree** (LC 1448, medium): pass down the largest value seen
- [ ] **Binary Tree Maximum Path Sum** (LC 124, hard): combines this pattern with pattern 1

## 3. Tree BFS, level by level

A queue visits the tree one level at a time: the root, then its children, then their children.

*Diagram: A queue visits the tree one level per round (level order · 3 rounds on a 5-node tree)*

+ 3
+ Round 1: the queue holds 3
+ 9
+ 20
+ Round 2: the queue holds 9, 20
+ 15
+ 7
+ Round 3: the queue holds 15, 7
+ 3 — 9, 20
+ 20 — 15, 7

### Why it works

A queue gives nodes back in the order they were added. Children are added behind everything already waiting, so every node of the current level comes out before any child does.

### When to use it

- The question mentions levels: level order, the right side view, the minimum depth.

Wording that points to it:

- “Return the **level order** traversal of the tree.”
- “Return the values you can see from the **right side**.”
- “Return the **zigzag** level order.”

### How to think about it

1. **Put the root in a queue.**
2. **Each round, count the nodes in the queue.** That count is one whole level. Take exactly that many out.
3. **As you take each node out, add its children to the back.** They wait for the next round.

### Code

```python
from collections import deque

def level_order(root):
    if not root:                           # an empty tree has no levels
        return []
    result = []                            # one list per level
    queue = deque([root])                  # nodes waiting to be visited
    while queue:
        level = []                         # values of the level being visited
        for _ in range(len(queue)):        # exactly the nodes of this level
            node = queue.popleft()         # take the next node of the level
            level.append(node.val)
            if node.left:
                queue.append(node.left)    # children wait for the next round
            if node.right:
                queue.append(node.right)
        result.append(level)               # this level is finished
    return result
```

### Step by step

On the tree in the picture.

| Round | Queue at the start | Nodes taken out | Children added | `result` after |
| --- | --- | --- | --- | --- |
| 1 | 3 | 3 | 9, 20 | \[\[3\]\] |
| 2 | 9, 20 | 9, 20 | 15, 7 | \[\[3\], \[9, 20\]\] |
| 3 | 15, 7 | 15, 7 | none | \[\[3\], \[9, 20\], \[15, 7\]\] |

The queue is empty after round 3, so the loop ends.

### Watch out

- Not fixing the level size before the inner loop, so children of this level get mixed into it.
- Using `list.pop(0)`, which is slow. Use `deque.popleft()`.

### Problems

- [ ] **Binary Tree Level Order Traversal** (LC 102, medium, core): the base template
- [ ] **Binary Tree Right Side View** (LC 199, medium): the last node of each level
- [ ] **Binary Tree Zigzag Level Order Traversal** (LC 103, medium): reverse every second level

## 4. Binary search tree property

In a binary search tree, everything to the left of a node is smaller and everything to the right is larger. So visiting left, node, right gives the values in sorted order, and one comparison tells you which side to search.

*Diagram: Left, node, right visits a BST in sorted order (BST · in-order visit of a 5-node tree)*

+ 4
+ 2
+ 6
+ 1
+ 3
+ Left of a node: smaller values. · Right of a node: larger values. · Visit left, node, right: · 1, 2, 3, 4, 6 · The kth smallest is the kth node visited.
+ 4 — 2, 6
+ 2 — 1, 3

### Why it works

The rule “smaller on the left, larger on the right” holds at every node. So “everything in the left part, then the node, then everything in the right part” lists the values from smallest to largest. For the same reason, one comparison at a node rules out a whole side.

### When to use it

- The problem says “binary search tree”.
- It asks for the kth smallest, the closest value, or the lowest common ancestor in a BST.

Wording that points to it:

- “Given the root of a **binary search tree**, return the **kth smallest** value.”
- “Find the **lowest common ancestor** of two nodes in a **BST**.”

### How to think about it

1. **Is the question about order?** For the kth smallest or sorted output, visit left, node, right and count as you go.
2. **Is it about finding something?** Compare with the current node and go left or right. Never search both sides.
3. **Is it about a common ancestor?** It is the first node where the two targets go different ways.

### Code

```python
def kth_smallest(root, k):
    stack = []                       # waiting list: nodes whose left side is being handled
    node = root                      # walker: the spot being explored now
    while stack or node:             # something is waiting, or there is a spot to explore
        while node:                  # walk left as far as possible
            stack.append(node)       # remember each node passed on the way
            node = node.left
        node = stack.pop()           # the next value in sorted order
        k -= 1                       # count it
        if k == 0:
            return node.val          # this is the kth one
        node = node.right            # now explore its right side

def lca_bst(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left         # both targets are smaller: go left
        elif p.val > node.val and q.val > node.val:
            node = node.right        # both are larger: go right
        else:
            return node              # they split here, or one of them is this node
```

### Step by step

`kth_smallest` with k = 3 on the tree in the picture.

| Round | Walking left adds | Popped and counted | k after | Walker moves to |
| --- | --- | --- | --- | --- |
| 1 | 4, 2, 1 | 1 | 2 | the right child of 1, which is empty |
| 2 | nothing | 2 | 1 | 3, the right child of 2 |
| 3 | 3 | 3 | 0: return 3 |  |

**Two variables, two jobs, in the loop version of `kth_smallest`.** Keep them separate and the code stays short.

- **`node` is the walker:** the spot being explored now. It may be empty.
- **`stack` is the waiting list:** nodes already passed on the way down. Everything on it has had its left side handled, so popping one means “visit it now”.

Every round does three things: walk left and add each node to the waiting list, pop one and count it, then move the walker to its right child. Every node is counted at the pop, whether or not it has a right child.

### Watch out

- Ignoring the ordering and treating it as a plain tree. It still works but is slower, and interviewers expect you to use the property.
- Being off by one on k.

### Problems

- [ ] **Kth Smallest Element in a BST** (LC 230, medium, core): in-order walk with a counter
- [ ] **Lowest Common Ancestor of a Binary Search Tree** (LC 235, medium): find where the targets split

## 5. Graph traversal with a visited set

Start at one place, visit everything connected to it, and tick each place off so you never visit it twice. The number of times you have to start again is the number of separate groups.

*Diagram: Three starts tick off three islands (number of islands · 3 fills on a 4 by 4 grid)*

+ 1
+ 1
+ 1
+ 2
+ 3
+ 3
+ First unticked land cell: start fill 1. · It ticks off all 3 connected cells. · Next unticked land cell: start fill 2. · Next unticked land cell: start fill 3. · 3 starts, so 3 islands.

### Why it works

A fill that starts at one cell reaches exactly the cells connected to it, and ticks all of them. So any land cell still unticked afterwards must belong to a different group. The number of fills you start is therefore the number of groups.

### When to use it

- The question is about things that are connected: islands, regions, groups of friends, “can you reach”.
- The input is a grid, or a list of connections between items.

Wording that points to it:

- “Return the **number of islands**.”
- “Return a **deep copy** of the connected graph.”
- “Return the **area of the largest island**.”

### How to think about it

1. **What are the neighbours of one place?** In a grid: up, down, left, right. In a graph: the items it is connected to.
2. **How do I tick a place off?** Add it to a `seen` set the moment you first reach it.
3. **Where do I start?** Loop over every place. Each time you find one that is not ticked, start a fill there and add 1 to the count.

### Code

```python
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def fill(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:   # off the grid
            return
        if grid[r][c] != "1" or (r, c) in seen:        # water, or already ticked
            return
        seen.add((r, c))                               # tick it off
        fill(r + 1, c)                                 # then visit the 4 neighbours
        fill(r - 1, c)
        fill(r, c + 1)
        fill(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                fill(r, c)
                count += 1
    return count
```

### Step by step

On the grid in the picture. Cells are written as (row, column), and the scan goes left to right, top to bottom.

| The scan reaches | Unticked land? | The fill ticks off | `count` |
| --- | --- | --- | --- |
| (0, 0) | yes | (0, 0), (1, 0), (0, 1) | 1 |
| (0, 1) | no, already ticked |  | 1 |
| (1, 3) | yes | (1, 3) | 2 |
| (3, 0) | yes | (3, 0), (3, 1) | 3 |
| (3, 1) | no, already ticked |  | 3 |

Every other cell is water, so the answer is 3.

`fill` uses the recursion frame from section 1. The two checks at the top are its “empty spot”. After them it does its own job, the tick, and asks its four neighbours.

The same idea in the other problems:

| Problem | A place is | Ticking off records |
| --- | --- | --- |
| Number of Islands | A land cell | That the cell was visited |
| Max Area of Island | A land cell | That it was visited; the fill also returns how many cells it ticked |
| Clone Graph | A node | A dict from each original node to its copy, so a node reached twice returns the copy already made |

### Watch out

- Tick a place off when you first reach it, before visiting its neighbours. Otherwise two neighbours visit each other forever.

### Problems

- [ ] **Number of Islands** (LC 200, medium, core): flood fill, count the starts
- [ ] **Clone Graph** (LC 133, medium, core): dict from original node to copy
- [ ] **Max Area of Island** (LC 695, medium): the fill returns the size
- [ ] **Pacific Atlantic Water Flow** (LC 417, medium): start from the two oceans and walk uphill

## 6. BFS for the shortest path

BFS spreads out one step at a time, like a ripple. It reaches everything 1 step away first, then everything 2 steps away, so the first time it reaches a place is the fewest steps to that place.

*Diagram: BFS reaches cells in order of distance from the start (BFS · fewest steps from the centre cell of a 3 by 5 grid)*

+ 3
+ 2
+ 1
+ 2
+ 3
+ 2
+ 1
+ 0
+ 1
+ 2
+ 3
+ 2
+ 1
+ 2
+ 3
+ Round 0: the start cell. · Round 1: every cell 1 step away. · Round 2: every cell 2 steps away. · Round 3: every cell 3 steps away. · The number in a cell is the fewest steps to it.

### Why it works

The queue holds every place that is k steps away before it holds any place that is k + 1 steps away. So the first time a place is reached, no shorter route to it can exist.

### When to use it

- The question asks for the fewest steps, moves or minutes, and every step costs the same.
- Several things spread at once, as in “how long until every orange is rotten”. Put all of them in the queue at the start.

Wording that points to it:

- “Return the **minimum number of minutes** until no fresh orange is left.”
- “Return the length of the **shortest path** from the top-left to the bottom-right.”
- “Return the **fewest transformations** needed to get from one word to the other.”

### How to think about it

1. **Where does the ripple start?** One place, or several at once. Put them all in a queue.
2. **What is one step?** Usually a move to a neighbour.
3. **Go round by round.** Take out everything that is in the queue now, add their unticked neighbours, and add 1 to the step count. The round in which you first reach the target is the answer.

### Code

In this grid 0 is an open cell and 1 is a wall.

```python
from collections import deque

def fewest_steps(grid, start, target):
    rows, cols = len(grid), len(grid[0])
    queue = deque([start])
    seen = {start}
    steps = 0
    while queue:
        for _ in range(len(queue)):              # everything in this round
            r, c = queue.popleft()
            if (r, c) == target:
                return steps
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in seen:
                    seen.add((nr, nc))           # tick off when added, not when taken out
                    queue.append((nr, nc))
        steps += 1                               # one round finished
    return -1
```

### Step by step

`fewest_steps(grid, (1, 2), (0, 0))` on the 3 by 5 grid in the picture, with every cell open.

| Round | `steps` during the round | Cells taken out of the queue | Target among them? |
| --- | --- | --- | --- |
| 1 | 0 | the start cell (1, 2) | no |
| 2 | 1 | the 4 cells one step away | no |
| 3 | 2 | the 6 cells two steps away | no |
| 4 | 3 | the 4 cells three steps away, which include (0, 0) | yes: return 3 |

The same idea in the problems here:

| Problem | The ripple starts from | One round is |
| --- | --- | --- |
| Rotting Oranges | Every rotten orange at once | One minute |
| Shortest Path in Binary Matrix | The top-left cell | One move, in 8 directions |
| Word Ladder | The start word | Changing one letter |

### Watch out

- DFS finds a path, not the shortest one. For fewest steps, use BFS.
- Tick a place off when you add it to the queue. Ticking it off later adds the same place many times.

### Problems

- [ ] **Rotting Oranges** (LC 994, medium, core): BFS from many starts
- [ ] **Shortest Path in Binary Matrix** (LC 1091, medium): BFS with eight directions
- [ ] **Word Ladder** (LC 127, hard): words are nodes, one-letter changes are edges

## 7. Topological sort

Some tasks must come before others. Keep taking any task that has nothing left waiting in front of it. If you run out of such tasks before placing them all, the rules go round in a circle.

*Diagram: Take a course only when nothing is left waiting in front of it (course order · 4 courses, 4 prerequisites)*

+ Course 0 · waits on 0
+ Course 1 · waits on 1
+ Course 2 · waits on 1
+ Course 3 · waits on 2
+ Order taken: · 0, 1, 2, 3 · Taking 0 frees 1 and 2. Taking 1 and 2 frees 3.
+ Course 0 → Course 1
+ Course 0 → Course 2
+ Course 1 → Course 3
+ Course 2 → Course 3

### Why it works

A task with nothing waiting in front of it is always safe to take next, and taking it can only free other tasks. If some tasks never become free, they must be waiting on each other in a circle, which is exactly a cycle.

### When to use it

- The question is about prerequisites, dependencies or a build order.
- It asks “can all of them be finished?” or “in what order?”

Wording that points to it:

- “You must take course b **before** course a. Can you **finish all** the courses?”
- “Return the **order** in which you should take the courses.”
- “Given a list of **dependencies**, find a valid build order.”

### How to think about it

1. **For each task, count how many tasks must come before it.**
2. **Take every task whose count is 0** and add it to the order.
3. **Each time you take a task, lower the count of the tasks that were waiting on it.** Any that reach 0 can be taken next. If the final order is shorter than the number of tasks, there is a cycle.

### Code

```python
from collections import deque

def find_order(num_courses, prerequisites):
    after = [[] for _ in range(num_courses)]   # after[c]: the courses that wait on c
    incoming = [0] * num_courses               # how many courses each one still waits on
    for course, needed in prerequisites:       # needed must come before course
        after[needed].append(course)
        incoming[course] += 1
    queue = deque(c for c in range(num_courses) if incoming[c] == 0)   # free to take now
    order = []
    while queue:
        c = queue.popleft()                    # take a course that is free
        order.append(c)
        for nxt in after[c]:                   # every course that was waiting on c
            incoming[nxt] -= 1                 # it waits on one course fewer
            if incoming[nxt] == 0:
                queue.append(nxt)              # now it is free too
    return order if len(order) == num_courses else []   # a shorter order means a cycle
```

### Step by step

On the four courses in the picture. The counts start as course 0: 0, course 1: 1, course 2: 1, course 3: 2.

| Course taken | `order` after | Counts lowered | Queue after |
| --- | --- | --- | --- |
| 0 | \[0\] | course 1 from 1 to 0, course 2 from 1 to 0 | 1, 2 |
| 1 | \[0, 1\] | course 3 from 2 to 1 | 2 |
| 2 | \[0, 1, 2\] | course 3 from 1 to 0 | 3 |
| 3 | \[0, 1, 2, 3\] | none | empty |

All four courses are in the order, so there is no cycle.

### Watch out

- Building the edges backwards. A pair `[course, needed]` means the edge runs from `needed` to `course`.
- Forgetting the cycle check at the end.

### Problems

- [ ] **Course Schedule** (LC 207, medium, core): is there a valid order at all
- [ ] **Course Schedule II** (LC 210, medium, core): return the order

## 8. Dijkstra, shortest path with costs

When steps have different costs, the route with the fewest steps is not always the cheapest. Dijkstra always continues from the cheapest place reached so far, so the first time it takes a place out, that cost is final.

*Diagram: The cheapest route to node 2 goes through node 3 (cheapest routes from node 1 · 4 nodes, 4 edges)*

+ Node 1 · best cost 0
+ Node 3 · best cost 1
+ Node 2 · best cost 3
+ Node 4 · best cost 4
+ Direct from 1 to 2 costs 4. Through 3 it costs 1 + 2 = 3.
+ Node 1 → Node 2: costs 4
+ Node 1 → Node 3: costs 1
+ Node 3 → Node 2: costs 2
+ Node 2 → Node 4: costs 1

### Why it works

Take the cheapest place that is not settled yet. Any other route to it would have to pass through a place that already costs at least as much, and no step has a negative cost, so no other route can be cheaper. That is why its cost is final the moment it is taken out.

### When to use it

- The connections have costs, such as time, price or distance, and the question asks for the cheapest or fastest route.
- No cost is negative.

Wording that points to it:

- “Each edge has a **travel time**. How long until the signal reaches **all nodes**?”
- “Find the route with the **minimum effort**.”
- “Find the **cheapest** price from the source to the destination.”

### How to think about it

1. **Keep a min-heap of (cost so far, place),** starting with (0, start).
2. **Take out the cheapest.** If that place is already settled, skip it. Otherwise its cost is now final.
3. **For each neighbour, add (cost so far + step cost, neighbour) to the heap.**

### Code

```python
import heapq

def network_delay_time(times, n, k):
    graph = {i: [] for i in range(1, n + 1)}   # node -> list of (neighbour, cost)
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {}                                  # settled nodes and their final cost
    heap = [(0, k)]                            # (cost so far, node), cheapest first
    while heap:
        d, node = heapq.heappop(heap)          # the cheapest entry
        if node in dist:                       # already settled at a lower cost
            continue
        dist[node] = d                         # this cost is final
        for nxt, w in graph[node]:
            if nxt not in dist:
                heapq.heappush(heap, (d + w, nxt))    # one possible cost for the neighbour
    return max(dist.values()) if len(dist) == n else -1   # the slowest node, or -1 if one is unreachable
```

### Step by step

On the four nodes in the picture, starting from node 1. Heap entries are (cost so far, node).

| Popped | What happens | Pushed | Settled so far |
| --- | --- | --- | --- |
| (0, 1) | node 1 is settled at 0 | (4, 2), (1, 3) | 1 at 0 |
| (1, 3) | node 3 is settled at 1 | (3, 2) | 1 at 0, 3 at 1 |
| (3, 2) | node 2 is settled at 3 | (4, 4) | 1 at 0, 3 at 1, 2 at 3 |
| (4, 2) | node 2 is already settled: skip |  | no change |
| (4, 4) | node 4 is settled at 4 |  | all four |

The largest settled cost is 4, so the answer is 4.

### Watch out

- Marking a node as done when it is pushed. With weights, it is only final when it is popped.
- Using Dijkstra when a weight is negative. It gives wrong answers there.

### Problems

- [ ] **Network Delay Time** (LC 743, medium, core): the base template
- [ ] **Path With Minimum Effort** (LC 1631, medium): the cost of a path is its largest step

## 9. Union-Find

Union-Find keeps track of which group each item is in. Every item points toward the leader of its group, and two items are in the same group when they have the same leader. This pattern is extra: do it after the 13 core problems.

*Diagram: Every node points toward the leader of its group (union-find · 3 nodes after 2 joins)*

+ Node 1 · points to 2
+ Node 2 · points to 3
+ Node 3 · leader of the group
+ Edge 1-2: different leaders, so join them. Node 1 points to 2. · Edge 1-3: leaders 2 and 3 differ, so join them. Node 2 points to 3. · Edge 2-3: both have leader 3, so this edge closes a cycle.
+ Node 1 → Node 2
+ Node 2 → Node 3

### Why it works

Two items are connected exactly when following their pointers ends at the same leader. Joining two groups then takes one change: point one leader at the other.

### When to use it

- Connections arrive one at a time, and you need to know whether two items are already connected.
- The question asks for the number of groups, or for the connection that closes a cycle.

Wording that points to it:

- “Return the **number of provinces**, where a province is a group of directly or indirectly connected cities.”
- “Return an edge that can be **removed** so that the graph becomes a tree.”

### How to think about it

1. **Start with every item as its own leader.**
2. **To find an item’s leader, follow the pointers** until you reach an item that points to itself.
3. **For each connection, find both leaders.** If they are the same, the two items were already connected. If not, point one leader at the other.

### Code

```python
def find_redundant_connection(edges):
    parent = list(range(len(edges) + 1))       # every node starts as its own leader

    def find(x):                               # the leader of x's group
        while parent[x] != x:                  # keep following pointers
            parent[x] = parent[parent[x]]      # shorten the path as you go
            x = parent[x]
        return x

    for a, b in edges:
        leader_a, leader_b = find(a), find(b)
        if leader_a == leader_b:               # already connected
            return [a, b]                      # so this edge closes a cycle
        parent[leader_a] = leader_b            # join the two groups
```

### Step by step

On the edges 1-2, 1-3, 2-3 from the picture.

| Edge | Leader of the first node | Leader of the second node | What happens | Pointers after |
| --- | --- | --- | --- | --- |
| 1-2 | 1 | 2 | different: join | 1 points to 2 |
| 1-3 | 2 | 3 | different: join | 1 points to 2, 2 points to 3 |
| 2-3 | 3 | 3 | the same: return \[2, 3\] | no change |

### Watch out

- Joining the two nodes directly instead of their leaders.
- Comparing `parent[a]` with `parent[b]` instead of `find(a)` with `find(b)`.

### Problems

- [ ] **Number of Provinces** (LC 547, medium): count the groups
- [ ] **Redundant Connection** (LC 684, medium): the edge whose ends share a leader
