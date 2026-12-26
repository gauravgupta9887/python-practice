# Dynamic programming patterns and practice problems

24 Dec 2026 · @Apoorv Agarwal

## How to use this sheet

Dynamic programming means solving a big problem by solving smaller versions of it once, writing each answer in a table, and building the big answer from those. Eight core problems fit the 12 hours planned for this topic.

- **Thursday:** Climbing Stairs, House Robber, Coin Change (sections 1 and 2).
- **Friday:** Word Break, Longest Increasing Subsequence, Unique Paths (sections 2, 3 and 4).
- **Saturday:** Longest Common Subsequence, Partition Equal Subset Sum (sections 5 and 6).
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

*Diagram: Each box is the sum of the two boxes before it (climbing stairs · ways to reach each of 6 steps)*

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

- [x] **Climbing Stairs** (LC 70, easy, core): the code above; write it from memory
- [x] **House Robber** (LC 198, medium, core): use the four answers in the table
- [ ] **Min Cost Climbing Stairs** (LC 746, easy): the same row, with a cost added
- [ ] **Decode Ways** (LC 91, medium): one or two digits back

## 2. Try every choice for the last step and keep the best

Sometimes a box can be reached in several ways, one for each choice you could make last. Work out what each choice gives, using boxes that are already filled, and keep the best. The picture finds the fewest coins that make 6 from coins of 1, 3 and 4.

*Diagram: The fewest coins for 6 comes from three smaller answers (coin change · fewest coins for amounts 0 to 6 with coins 1, 3, 4)*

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

| `a` | Last coin 1   | Last coin 3   | Last coin 4   | `need[a]` |
| --- | ------------- | ------------- | ------------- | --------- |
| 1   | need0 + 1 = 1 | does not fit  | does not fit  | 1         |
| 2   | need1 + 1 = 2 | does not fit  | does not fit  | 2         |
| 3   | need2 + 1 = 3 | need0 + 1 = 1 | does not fit  | 1         |
| 4   | need3 + 1 = 2 | need1 + 1 = 2 | need0 + 1 = 1 | 1         |
| 5   | need4 + 1 = 2 | need2 + 1 = 3 | need1 + 1 = 2 | 2         |
| 6   | need5 + 1 = 3 | need3 + 1 = 2 | need2 + 1 = 3 | 2         |

The answer is `need[6]`, which is 2.

### Watch out

- Start the boxes at infinity, not 0. A 0 would read as “this amount needs no coins”.
- Do not grab the largest coin first. The table tries every coin because the greedy choice can be wrong.

### Problems

- [ ] **Coin Change** (LC 322, medium, core): the code above; write it from memory
- [ ] **Word Break** (LC 139, medium, core): use the four answers in the table
- [ ] **Perfect Squares** (LC 279, medium): the coins are 1, 4, 9, 16 and so on
