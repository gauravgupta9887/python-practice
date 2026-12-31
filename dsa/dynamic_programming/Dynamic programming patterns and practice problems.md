# Dynamic programming patterns and practice problems

24 Dec 2026 · @Apoorv Agarwal

## How to use this sheet

Dynamic programming means solving a big problem by solving smaller versions of it once, writing each answer in a table, and building the big answer from those. Eight core problems fit the 12 hours planned for this topic.

- **Friday 25, done:** Climbing Stairs, House Robber, Coin Change (sections 1 and 2).
- **Saturday 26:** Word Break, Longest Increasing Subsequence, Unique Paths (sections 2, 3 and 4).
- **Sunday 27:** Longest Common Subsequence, Partition Equal Subset Sum (sections 5 and 6).
- **Time cap:** 45 minutes a problem. Then read a solution, type it once from a blank file, and move on.

## The four questions

Every dynamic programming problem is solved by answering these four questions, in this order, before writing any code.

1. **What does one box of my table mean?** Say it in one sentence, such as “`ways[i]` is the number of ways to reach step i”.
2. **How does a box get its value from earlier boxes?** This is the rule.
3. **Which boxes do I know without the rule?** These are the starting values.
4. **Which box is the final answer?**

If question 1 is answered clearly, the other three usually follow. If the code gets tangled, the sentence for question 1 is the thing to fix.

## Recognising it

| Wording in the problem | What it tells you |
| --- | --- |
| “**How many ways** can you...” | Count: a box is the sum of earlier boxes |
| “The **minimum** or **maximum** ... to reach...” | Best: a box is the best of several earlier boxes |
| “**Can you** make exactly...” | True or false: a box is true if any earlier choice makes it true |
| “The **longest** ... subsequence” | Best length ending at each position |

Two more signs: you make a choice at every step, and trying every combination would ask the same smaller question again and again.

## 1. A row where each answer uses the answers just before it

Write the answers in a row, from the smallest version of the problem up to the one you were asked. Each box is worked out from one or two boxes just before it. The picture counts the ways to climb 5 stairs taking 1 or 2 steps at a time.

![Diagram: Each box is the sum of the two boxes before it (climbing stairs · ways to reach each of 6 steps)](images/chart-1a9fde347d57edce.png)

+ step 0 · step 1 · step 2 · step 3 · step 4 · step 5
+ 1
+ 1
+ 2
+ 3
+ 5
+ 8 🟢
+ Step 5 is reached from step 4 or from step 3, so its box is 5 + 3 = 8.
+ 3 → 8
+ 5 → 8

### Why it works

The last move onto step 5 was either one step, from step 4, or two steps, from step 3. Those are the only two possibilities and they never overlap. So the ways to reach step 5 are the ways to reach step 4 plus the ways to reach step 3. The same holds for every step, so filling the row from left to right always uses boxes that are already filled.

### When to use it

- The answer for position i depends only on the answers one or two positions back.

Wording that points to it:

- “In **how many distinct ways** can you climb to the top?”
- “You cannot rob **two adjacent** houses. What is the **most** you can rob?”
- “In how many ways can the message be **decoded**?”

### How to think about it

Answer the four questions. Here they are for the first two problems:

| Question | Climbing Stairs | House Robber |
| --- | --- | --- |
| 1. What does a box mean? | `ways[i]`: the number of ways to reach step i | `best[i]`: the most money from houses 0 to i |
| 2. The rule | `ways[i - 1] + ways[i - 2]` | The larger of: skip this house, or rob it and add the best from two houses back |
| 3. Starting values | `ways[0] = 1`, `ways[1] = 1` | The best for the first house, and for the first two |
| 4. The answer | `ways[n]` | The last box |

### Code

```python
def climb_stairs(n):
    ways = [0] * (n + 1)          # ways[i]: the number of ways to reach step i
    ways[0] = 1                   # one way to be at the bottom: take no step
    if n >= 1:
        ways[1] = 1               # one way to reach step 1: a single step
    for i in range(2, n + 1):     # fill the row from left to right
        ways[i] = ways[i - 1] + ways[i - 2]   # the last move was 1 step or 2 steps
    return ways[n]                # the box for the top step
```

### Step by step

`climb_stairs(5)`. The row starts as `ways[0] = 1`, `ways[1] = 1`.

| `i` | `ways[i - 1]` | `ways[i - 2]` | `ways[i]` |
| --- | --- | --- | --- |
| 2 | 1 | 1 | 2 |
| 3 | 2 | 1 | 3 |
| 4 | 3 | 2 | 5 |
| 5 | 5 | 3 | 8 |

The answer is `ways[5]`, which is 8.

### Watch out

- Wrong starting values shift every answer after them. Check the first two boxes by hand.
- Only the last two boxes are ever used, so two variables can replace the row. Write the row version first, and shrink it only once it works.

### Problems

- [ ] **Climbing Stairs** (LC 70, easy, core): the code above; write it from memory
- [ ] **House Robber** (LC 198, medium, core): use the four answers in the table
- [ ] **Min Cost Climbing Stairs** (LC 746, easy): the same row, with a cost added
- [ ] **Decode Ways** (LC 91, medium): one or two digits back

## 2. Try every choice for the last step and keep the best

Sometimes a box can be reached in several ways, one for each choice you could make last. Work out what each choice gives, using boxes that are already filled, and keep the best. The picture finds the fewest coins that make 6 from coins of 1, 3 and 4.

![Diagram: The fewest coins for 6 comes from three smaller answers (coin change · fewest coins for amounts 0 to 6 with coins 1, 3, 4)](images/chart-0be279b8c62c65d8.png)

+ 0 · 1 · 2 · 3 · 4 · 5 · 6 · amount
+ 0
+ 1
+ 2
+ 1
+ 1
+ 2
+ 2 🟢
+ fewest coins that make it
+ To make 6 with coins 1, 3 and 4, try each coin as the last coin: · Last coin 1 leaves 5, which needs 2 coins: 3 coins in all. · Last coin 3 leaves 3, which needs 1 coin: 2 coins in all. · Last coin 4 leaves 2, which needs 2 coins: 3 coins in all. · The smallest is 2: the coins 3 and 3.

### Why it works

Whatever the best way to make 6 is, it ends with some last coin. Take that coin away, and what remains must be a best way to make the smaller amount, or the whole thing could be improved. So trying every coin as the last coin, with the best answer for what remains, cannot miss the best answer. Always taking the largest coin does miss it here: 4 + 1 + 1 uses three coins, and 3 + 3 uses two.

### When to use it

- A box depends on several earlier boxes, one for each choice available.
- The question asks for the fewest, the most, or whether something is possible at all.

Wording that points to it:

- “Return the **fewest coins** needed to make up the amount.”
- “Can the string be **segmented** into words from the dictionary?”
- “Return the **least number** of perfect squares that add up to n.”

### How to think about it

The four questions, for the two core problems:

| Question | Coin Change | Word Break |
| --- | --- | --- |
| 1. What does a box mean? | `need[a]`: the fewest coins that make amount a | `can[i]`: True if the first i letters can be split into words |
| 2. The rule | 1 + the smallest `need[a - c]` over every coin c that fits | True if some word ends at position i and the part before that word is True |
| 3. Starting values | `need[0] = 0`; every other box starts at infinity, meaning “not possible yet” | `can[0] = True`: the empty string needs no words |
| 4. The answer | `need[amount]`, or -1 if it is still infinity | `can[len(s)]` |

### Code

```python
def coin_change(coins, amount):
    INF = float("inf")                 # stands for "cannot be made yet"
    need = [INF] * (amount + 1)        # need[a]: the fewest coins that make amount a
    need[0] = 0                        # amount 0 needs no coins
    for a in range(1, amount + 1):     # fill the row from left to right
        for c in coins:                # try each coin as the last coin used
            if c <= a:                 # the coin fits
                need[a] = min(need[a], need[a - c] + 1)   # the rest, plus this one coin
    return need[amount] if need[amount] != INF else -1
```

### Step by step

`coin_change([1, 3, 4], 6)`. The row starts with `need[0] = 0`.

| `a` | Last coin 1 | Last coin 3 | Last coin 4 | `need[a]` |
| --- | --- | --- | --- | --- |
| 1 | need\[0\] + 1 = 1 | does not fit | does not fit | 1 |
| 2 | need\[1\] + 1 = 2 | does not fit | does not fit | 2 |
| 3 | need\[2\] + 1 = 3 | need\[0\] + 1 = 1 | does not fit | 1 |
| 4 | need\[3\] + 1 = 2 | need\[1\] + 1 = 2 | need\[0\] + 1 = 1 | 1 |
| 5 | need\[4\] + 1 = 2 | need\[2\] + 1 = 3 | need\[1\] + 1 = 2 | 2 |
| 6 | need\[5\] + 1 = 3 | need\[3\] + 1 = 2 | need\[2\] + 1 = 3 | 2 |

The answer is `need[6]`, which is 2.

### Watch out

- Start the boxes at infinity, not 0. A 0 would read as “this amount needs no coins”.
- Do not grab the largest coin first. The table tries every coin because the greedy choice can be wrong.

### Problems

- [ ] **Coin Change** (LC 322, medium, core): the code above; write it from memory
- [ ] **Word Break** (LC 139, medium, core): use the four answers in the table
- [ ] **Perfect Squares** (LC 279, medium): the coins are 1, 4, 9, 16 and so on

## 3. Look back at every earlier box (longest increasing subsequence)

Box `i` holds the length of the longest increasing run of picks that ends exactly at number `i`. To fill it, look at every earlier number that is smaller, take the best of their boxes, and add 1.

![Diagram: Each box looks back at every smaller number before it (longest increasing subsequence · filling the box for 5 in 3, 1, 4, 2, 5)](images/chart-7f29cde973a54a8a.png)

*The text below describes the image above and may be incomplete or inexact.*

+ nums
+ 3 (nums)
+ 1 (nums)
+ 4 (nums)
+ 2 (nums)
+ 5 (nums)
+ best · 2 + 1 = 3
+ 1 \[1\] (best)
+ 1 \[2\] (best)
+ 2 \[1\] (best)
+ 2 \[2\] (best)
+ 3 (highlighted) (best)
+ 5 can follow 3, 1, 4 or 2: each is smaller and comes earlier.
+ The two bold arrows come from the longest runs (length 2), so the box for 5 is 2 + 1 = 3.
+ 1 \[1\] → 3
+ 1 \[2\] → 3
+ 2 \[1\] → 3
+ 2 \[2\] → 3

### Why it works

Any increasing run that ends at number `i` has a number just before it in the run. That number comes earlier in the list and is smaller. The part of the run up to that number is itself the longest run ending there, because otherwise you could swap in a longer one. So the best run ending at `i` is 1 more than the best box among the earlier, smaller numbers. If no earlier number is smaller, the run is the number alone, with length 1.

The run can end at any number, so the answer is the largest box, not the last one. This is the same idea as your first House Robber version, where each box meant “the best if I take this one” and the answer was the largest box.

### When to use it

- You pick items from a list, keep their order, and may skip any of them.
- Whether an item can be picked depends on the item picked just before it.

Wording that points to it:

- “longest increasing subsequence”
- “longest chain”, where each item must fit after the previous one
- “subsequence”, which means you may skip items. “Subarray” or “substring” means no skipping, and that points to a sliding window or to the largest stretch sum.

### How to think about it

| Question | Answer for this problem |
| --- | --- |
| What does a box mean? | `best[i]` is the length of the longest increasing run that ends at `nums[i]` |
| What is the rule? | `best[i]` = 1 + the largest `best[j]` among earlier `j` with `nums[j] < nums[i]` |
| What are the starting values? | Every box starts at 1: a number alone is a run of length 1 |
| Which box is the answer? | The largest box |

Try writing the code now, before you read the next part.

### Code

```python
def length_of_lis(nums):
    if not nums:                         # an empty list has no run
        return 0
    best = [1] * len(nums)               # every number alone is a run of length 1
    for i in range(len(nums)):           # fill box i
        for j in range(i):               # look at every earlier number
            if nums[j] < nums[i]:        # nums[i] can follow nums[j]
                best[i] = max(best[i], best[j] + 1)   # extend the run that ended at j
    return max(best)                     # the run can end anywhere
```

There are two loops, so it takes about n × n steps. A faster version uses binary search. Learn it only after this one is solid.

### Step by step

`length_of_lis([3, 1, 4, 2, 5])`. Every box starts at 1.

| i | nums\[i\] | Earlier numbers that are smaller, with their boxes | best\[i\] |
| --- | --- | --- | --- |
| 0 | 3 | none | 1 |
| 1 | 1 | none | 1 |
| 2 | 4 | 3 (box 1), 1 (box 1) | 1 + 1 = 2 |
| 3 | 2 | 1 (box 1) | 1 + 1 = 2 |
| 4 | 5 | 3 (box 1), 1 (box 1), 4 (box 2), 2 (box 2) | 2 + 1 = 3 |

The answer is the largest box, which is 3. One such run is 1, 4, 5.

### Watch out

- Return `max(best)`, not `best[-1]`. For `[1, 2, 3, 0]` the last box is 1 and the answer is 3.
- “Strictly increasing” means `<`. If equal numbers are allowed, use `<=`.
- An empty list has no largest box, so handle it first.

### Problems

- [ ] Longest Increasing Subsequence (LC 300)
- [ ] Later, optional: Longest String Chain (LC 1048). It has the same shape: a word can follow a shorter word that becomes it by adding one letter.

## 4. A grid: each cell uses the cell above and the cell to its left (unique paths)

When you can only move right or down, a cell can be reached from just two places: the cell above it and the cell to its left. So the number of ways to reach a cell is the sum of those two cells.

![Diagram: Each cell adds the cell above and the cell to its left (unique paths · a 3 by 3 grid, moving only right or down)](images/chart-4d73de4ed93bf4fe.png)

+ 1
+ 1
+ 1
+ 1
+ 2
+ 3 \[1\]
+ 1
+ 3 \[2\]
+ 6 (highlighted)
+ start
+ 3 + 3 = 6 paths
+ The first row and the first column are all 1: there is only one way to walk along an edge.
+ The highlighted cell is the answer: 3 paths arrive from above and 3 from the left.
+ 3 \[1\] → 6
+ 3 \[2\] → 6

### Why it works

Every path into a cell makes its last move either down from the cell above or right from the cell to the left. Those two groups of paths never overlap, and together they are all the paths. So the ways to reach a cell = the ways to reach the cell above + the ways to reach the cell to the left.

Cells in the first row can only be reached by moving right all the way. Cells in the first column can only be reached by moving down all the way. So each of them has exactly 1 way.

### When to use it

- The input is a grid, and moves go only right and down, so you never return to a cell.
- A cell’s answer depends only on neighbours that were filled earlier.
- Comparing two strings letter by letter uses the same kind of table. That is section 5.

Wording that points to it:

- “a robot can only move right or down”
- “how many paths from the top-left corner to the bottom-right corner”
- “the path through the grid with the smallest total cost”

### How to think about it

| Question | Answer for this problem |
| --- | --- |
| What does a box mean? | `ways[r][c]` is the number of paths from the top-left corner to the cell in row `r`, column `c` |
| What is the rule? | `ways[r][c] = ways[r-1][c] + ways[r][c-1]` |
| What are the starting values? | The first row and the first column are all 1 |
| Which box is the answer? | The bottom-right cell |

Try writing the code now, before you read the next part.

### Code

```python
def unique_paths(rows, cols):
    ways = [[1] * cols for _ in range(rows)]     # start every cell at 1; row 0 and column 0 stay 1
    for r in range(1, rows):                     # row by row, from the second row
        for c in range(1, cols):                 # left to right, from the second column
            ways[r][c] = ways[r - 1][c] + ways[r][c - 1]   # from above + from the left
    return ways[rows - 1][cols - 1]              # the bottom-right corner
```

It fills each cell once, so it takes rows × columns steps.

### Step by step

`unique_paths(3, 3)`. The first row and the first column are all 1, so four cells are left to fill.

| Cell (row, column) | Above | Left | ways |
| --- | --- | --- | --- |
| (1, 1) | 1 | 1 | 2 |
| (1, 2) | 1 | 2 | 3 |
| (2, 1) | 2 | 1 | 3 |
| (2, 2) | 3 | 3 | 6 |

The answer is `ways[2][2]`, which is 6.

### Watch out

- Build the table with `[[1] * cols for _ in range(rows)]`. Writing `[[1] * cols] * rows` makes every row the same list, so changing one row changes all of them.
- Fill row by row and left to right, so the cell above and the cell to the left are already filled when you need them.
- The row comes first: `ways[r][c]`. Swapping the two works on a square grid and fails on any other.

### Problems

- [ ] Unique Paths (LC 62)
- [ ] Minimum Path Sum (LC 64). Hint: it is the same table. A box means the cheapest cost to reach that cell. The rule takes the smaller of the cell above and the cell to the left, then adds the cell’s own cost. The first row and the first column are running sums.

## 5. Two strings: a table with one string along each side (longest common subsequence)

Put one string down the side of a table and the other along the top. Each box holds the answer for the first few letters of each string. A box is filled from three neighbours: the box above, the box to the left, and the box diagonally up-left.

![Diagram: Matching letters add 1 to the box diagonally up-left (longest common subsequence · the table for abc and ac)](images/chart-81280b6114dba27e.png)

+ empty · a · c
+ empty · a · b · c
+ 0 (empty)
+ 0 (a)
+ 0 (c)
+ 0 (empty) (a)
+ 1 (a) (a)
+ 1 (c) (a)
+ 0 (empty) (b)
+ 1 (a) (b)
+ 1 (c) (b)
+ 0 (empty) (c)
+ 1 (a) (c)
+ 2 (c) (c)
+ c = c, so 1 + 1 = 2
+ Rows are the letters of abc and columns are the letters of ac. Row 0 and column 0 stand for an empty string.
+ Letters match: 1 + the box diagonally up-left. No match: the larger of the box above and the box to the left.
+ 1 → 2

### Why it works

Look only at the last letter of each piece.

If the two last letters are the same, that letter can be the last letter of the common subsequence. Remove it from both pieces, and what remains is a smaller version of the same question. Its answer is the box diagonally up-left, so this box is that answer plus 1.

If the two last letters differ, they cannot both be the last matched letter. So at least one of them can be dropped without losing anything. Dropping the last letter of the first string gives the box above. Dropping the last letter of the second string gives the box to the left. Take the larger of the two.

### When to use it

- The input is two strings or two lists, and you compare them letter by letter.
- Letters must keep their order, and you may skip letters.

Wording that points to it:

- “longest common subsequence”
- “the fewest edits to turn one word into another”
- “the fewest deletions to make two strings equal”

### How to think about it

| Question | Answer for this problem |
| --- | --- |
| What does a box mean? | `best[i][j]` is the length of the longest common subsequence of the first `i` letters of `a` and the first `j` letters of `b` |
| What is the rule? | Letters match: `best[i-1][j-1] + 1`. Otherwise: the larger of `best[i-1][j]` and `best[i][j-1]` |
| What are the starting values? | Row 0 and column 0 are all 0, because an empty string has nothing in common with anything |
| Which box is the answer? | The bottom-right box |

Try writing the code now, before you read the next part.

### Code

```python
def longest_common_subsequence(a, b):
    rows, cols = len(a) + 1, len(b) + 1               # one extra row and column for "empty"
    best = [[0] * cols for _ in range(rows)]          # row 0 and column 0 stay 0
    for i in range(1, rows):                          # i letters of a
        for j in range(1, cols):                      # j letters of b
            if a[i - 1] == b[j - 1]:                  # the last letters match
                best[i][j] = best[i - 1][j - 1] + 1   # 1 + the box diagonally up-left
            else:
                best[i][j] = max(best[i - 1][j], best[i][j - 1])   # drop a letter from a, or from b
    return best[rows - 1][cols - 1]                   # the bottom-right box
```

It fills each box once, so it takes len(a) × len(b) steps.

### Step by step

`longest_common_subsequence("abc", "ac")`. Row 0 and column 0 are all 0, so six boxes are left to fill.

| Letter of a | Letter of b | Match? | Boxes used | best |
| --- | --- | --- | --- | --- |
| a | a | yes | diagonal 0 | 0 + 1 = 1 |
| a | c | no | above 0, left 1 | 1 |
| b | a | no | above 1, left 0 | 1 |
| b | c | no | above 1, left 1 | 1 |
| c | a | no | above 1, left 0 | 1 |
| c | c | yes | diagonal 1 | 1 + 1 = 2 |

The answer is the bottom-right box, which is 2. The common subsequence is “ac”.

### Watch out

- The table has one more row and column than the strings have letters. So box `(i, j)` is about the letters `a[i - 1]` and `b[j - 1]`. Most mistakes in this problem are this off-by-one.
- A subsequence may skip letters. A substring may not, and that is a different problem.
- Build the table with a list comprehension, as in section 4.

### Problems

- [ ] Longest Common Subsequence (LC 1143)
- [ ] Later, optional: Edit Distance (LC 72). Hint: it is the same table. A box means the fewest edits. Letters match: copy the diagonal box. Otherwise: 1 + the smallest of the diagonal box, the box above and the box to the left.

## 6. Take it or leave it: can some of the numbers add up to a target (partition equal subset sum)

Keep one box for every sum from 0 to the target. A box says whether that sum can be made from the numbers considered so far. Each new number can be taken or left, and taking it makes new sums reachable.

![Diagram: Each new number makes more sums reachable (partition equal subset sum · reachable sums for 3, 1, 4)](images/chart-c28c9f649cec2ac6.png)

+ sum · 0 · 1 · 2 · 3 · 4
+ start · after 3 · after 1 · after 4
+ yes (start)
+ no (start)
+ no (start)
+ no (start)
+ no (start)
+ yes (after 3)
+ no (after 3)
+ no (after 3)
+ yes \[1\] (after 3)
+ no (after 3)
+ yes (after 1)
+ yes (after 1)
+ no (after 1)
+ yes (after 1)
+ yes \[2\] (after 1)
+ yes (after 4)
+ yes (after 4)
+ no (after 4)
+ yes (after 4)
+ yes (after 4)
+ 4 - 1 = 3
+ Numbers 3, 1, 4. Each row shows which sums can be made once one more number has been considered.
+ With the number 1, sum 4 becomes reachable because 4 - 1 = 3 was reachable in the row above.
+ yes \[1\] → yes \[2\]

### Why it works

Splitting a list into two halves with equal sums is the same as finding some numbers that add up to half the total. The rest then add up to the other half.

Now consider one number `x` at a time. A sum `s` can be made using `x` exactly when `s - x` could already be made without `x`. So for each `x`, look at every sum `s` and ask whether `s - x` was reachable before.

The sums are visited from high to low. That way `reach[s - x]` still holds the answer from before `x`, and `x` is used at most once.

### When to use it

- Each item can be used at most once: take it or leave it.
- You are asked whether a total can be reached, or for the best total within a limit.

Wording that points to it:

- “can the list be split into two parts with equal sums”
- “is there a subset that adds up to the target”
- “each item can be chosen at most once”

Compare this with Coin Change in section 2, where a coin can be used any number of times.

### How to think about it

| Question | Answer for this problem |
| --- | --- |
| What does a box mean? | `reach[s]` is True when some of the numbers considered so far add up to `s` |
| What is the rule? | For a new number `x`: `reach[s]` becomes True if `reach[s - x]` was True before `x` |
| What are the starting values? | `reach[0]` is True, because taking nothing adds up to 0. Every other box is False |
| Which box is the answer? | `reach[target]`, where the target is half the total |

Try writing the code now, before you read the next part.

### Code

```python
def can_partition(nums):
    total = sum(nums)
    if total % 2 == 1:                        # an odd total cannot be split into two equal halves
        return False
    target = total // 2                       # each half must add up to this
    reach = [False] * (target + 1)            # reach[s]: can some numbers add up to s?
    reach[0] = True                           # taking nothing adds up to 0
    for x in nums:                            # consider one number at a time
        for s in range(target, x - 1, -1):    # from high to low, so x is used at most once
            if reach[s - x]:                  # s - x could be made without x
                reach[s] = True               # so s can be made by taking x
    return reach[target]
```

It takes (how many numbers) × (target) steps.

### Step by step

`can_partition([3, 1, 4])`. The total is 8, so the target is 4.

|  | sum 0 | sum 1 | sum 2 | sum 3 | sum 4 |
| --- | --- | --- | --- | --- | --- |
| start | yes | no | no | no | no |
| after 3 | yes | no | no | yes | no |
| after 1 | yes | yes | no | yes | yes |
| after 4 | yes | yes | no | yes | yes |

After 3: sum 3 is reachable because 3 - 3 = 0 was reachable. After 1: sum 4 is reachable because 4 - 1 = 3 was reachable, and sum 1 because 1 - 1 = 0 was. The answer is `reach[4]`, which is True: 3 + 1 on one side and 4 on the other.

### Watch out

- Visit the sums from high to low. From low to high, one number gets used twice: with a single 3, sum 3 becomes reachable and then sum 6 uses it again.
- An odd total can never be split, so return False before building anything.
- The loop direction is the difference from Coin Change. There each coin may be reused, so the order does not need this care.

### Problems

- [ ] Partition Equal Subset Sum (LC 416)
- [ ] Later, optional: Target Sum (LC 494). Hint: use the same boxes, with each box holding a count of ways in place of yes or no.
