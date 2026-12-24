# Array patterns and practice problems

Dec 16, 2026 · @Apoorv Agarwal

## How to use this sheet

Ten patterns cover almost every array question. Do the 16 problems marked **core** first, which fits the 8 hours planned for arrays and strings, then the rest as time allows.

- **Size:** 60 problems in all. The core set is about 8 hours at 30 minutes each; the full sheet is roughly 30 hours.
- **Before coding:** spend up to 5 minutes naming the pattern and saying the approach and its time and space cost aloud.
- **Time cap:** 30 minutes a problem. If you are stuck, read the approach, close it, and write the code yourself.
- **Next day:** re-solve anything you needed help with. That re-solve is what makes it stick.
- **Log it:** add each session to the Daily Learning Log under DSA, Arrays & strings, with the hours spent.

## Recognising the pattern

The wording of a problem usually points to its pattern.

| Signal in the problem | Pattern |
| --- | --- |
| Sorted array; find a pair or triplet with a target | Two pointers |
| Longest, shortest or count of a contiguous subarray or substring under a condition | Sliding window |
| Many range-sum queries, or "subarray sums to k" with negative numbers | Prefix sums |
| "Have I seen this before", counting, grouping | Hashing |
| Largest sum or product of a contiguous subarray | Kadane |
| Overlaps, meetings, merging ranges | Sorting and intervals |
| Sorted or rotated input, or "smallest value that works" | Binary search |
| Next greater or smaller element, spans, window maximum | Monotonic stack or deque |
| Values in 1..n, O(1) extra space, find the missing or duplicate | In-place tricks |
| Grid traversal, rotate, spiral | Matrix |

## 1. Two pointers

Put one pointer at each end of a sorted row and move them toward each other. Each move rules out one number for good, so a single pass is enough. The picture looks for two numbers that add up to 9.

*Diagram: Two pointers close in from both ends of a sorted row (two pointers · finding a pair that sums to 9 in 3 steps)*

+ 1 · 2 · 4 · 7 · 11
+ 1 + 11 = 12 is too big: move the right pointer left
+ 1 + 7 = 8 is too small: move the left pointer right
+ 2 + 7 = 9: found

### Why it works

The row is sorted, so moving the right pointer left can only make the sum smaller, and moving the left pointer right can only make it larger. When the sum is too big, the right number is too big even with the smallest partner still in play, so it can never be part of an answer and is dropped for good. The same holds in mirror image when the sum is too small.

### When to use it

- The input is sorted, and you need a pair or a triple that meets a condition.
- You compare items from both ends: a palindrome check, or the widest container.

Wording that points to it:

- “Given a **sorted** array, find **two numbers** that add up to the target.”
- “Find two lines that together hold the **most water**.”
- “Check whether the string reads the same **from both ends**.”

### How to think about it

1. **Where do the two pointers start?** Usually at the two ends.
2. **What do I compare?** For a pair sum: the two numbers added, against the target.
3. **Which pointer moves?** Too big: move the right one left. Too small: move the left one right.

### Code

```python
def pair_with_sum(nums, target):          # nums must be sorted
    left, right = 0, len(nums) - 1        # one pointer at each end
    while left < right:                   # stop when they meet
        total = nums[left] + nums[right]  # the pair being tested
        if total == target:
            return [left, right]          # found: return the two positions
        if total < target:
            left += 1                     # too small: need a bigger number
        else:
            right -= 1                    # too big: need a smaller number
    return []                             # the pointers met: no pair exists
```

### Step by step

On `[1, 2, 4, 7, 11]` with target 9, as in the picture.

| Step | `left` is on | `right` is on | Sum | What happens |
| --- | --- | --- | --- | --- |
| 1 | 1 | 11 | 12 | too big: `right` moves left |
| 2 | 1 | 7 | 8 | too small: `left` moves right |
| 3 | 2 | 7 | 9 | found: return positions \[1, 3\] |

### Watch out

- Using opposite ends on data that is not sorted.
- In 3Sum, not skipping repeated values, which returns the same triplet twice.

* [x] **Two Sum II, Input Array Is Sorted** (LC 167, medium, core): opposite ends
* [x] **3Sum** (LC 15, medium, core): sort, fix one number, two pointers on the rest, skip duplicates
* [x] **Container With Most Water** (LC 11, medium, core): always move the shorter side
* [ ] **Move Zeroes** (LC 283, easy): slow and fast
* [ ] **Remove Duplicates from Sorted Array** (LC 26, easy): slow and fast
* [ ] **Merge Sorted Array** (LC 88, easy): fill from the back
* [ ] **Trapping Rain Water** (LC 42, hard): two pointers with a running maximum on each side

## 2. Sliding window

Keep a window over a stretch of the row. Grow it on the right one item at a time. When it breaks the rule, shrink it from the left until it is fine again. The picture finds the longest stretch with no repeated letter.

*Diagram: The window grows on the right and shrinks on the left (sliding window · longest stretch without a repeated letter in abcab)*

+ a · b · c · a · b
+ Window a, b, c has no repeats: length 3
+ Next a repeats: drop the left a. Window is b, c, a
+ Next b repeats: drop the left b. Window is c, a, b
+ Longest window seen: 3

### Why it works

A window that breaks the rule cannot be fixed by growing it further to the right. Only removing items from the left can fix it. Each item enters the window once and leaves at most once, so the whole row is handled in one pass.

### When to use it

- The question asks for the longest or shortest stretch that meets a rule, and the items in the stretch sit next to each other.

Wording that points to it:

- “Find the **longest substring** without repeating characters.”
- “Find the **shortest subarray** whose sum is at least the target.”
- “Find the largest sum of any **k consecutive** elements.”

### How to think about it

1. **What makes a window good?** No repeated letter, or a sum of at least k.
2. **Add the next item on the right.**
3. **While the window breaks the rule, remove items from the left.** Then record the best window so far.

### Code

```python
def longest_without_repeat(s):
    seen = set()                          # the letters inside the window
    left = 0                              # left edge of the window
    best = 0                              # longest good window so far
    for right, ch in enumerate(s):        # grow the window by one letter
        while ch in seen:                 # the new letter is already inside
            seen.remove(s[left])          # drop the leftmost letter
            left += 1                     # the window shrinks from the left
        seen.add(ch)                      # the window is good again
        best = max(best, right - left + 1)   # its length is right - left + 1
    return best
```

### Step by step

On `"abcab"`, as in the picture.

| `right` | New letter | Already in the window? | Window after | `best` |
| --- | --- | --- | --- | --- |
| 0 | a | no | a | 1 |
| 1 | b | no | ab | 2 |
| 2 | c | no | abc | 3 |
| 3 | a | yes: the left a is removed | bca | 3 |
| 4 | b | yes: the left b is removed | cab | 3 |

### Watch out

- Using it for sums when the numbers can be negative.
- Recording the answer in the wrong place, before the window is valid again.

* [x] **Longest Substring Without Repeating Characters** (LC 3, medium, core): variable window with last-seen index
* [x] **Minimum Size Subarray Sum** (LC 209, medium, core): shrink while the window is valid
* [ ] **Maximum Average Subarray I** (LC 643, easy): fixed window
* [ ] **Max Consecutive Ones III** (LC 1004, medium): at most k zeros in the window
* [ ] **Longest Repeating Character Replacement** (LC 424, medium): window length minus most frequent count
* [ ] **Permutation in String** (LC 567, medium): fixed window with character counts
* [ ] **Fruit Into Baskets** (LC 904, medium): at most two distinct values
* [ ] **Minimum Window Substring** (LC 76, hard): counts of what is still needed

## 3. Prefix sums and difference arrays

Keep a running total as you walk along the row. The sum of any stretch is the total at its end minus the total just before its start, so no stretch ever has to be added up again.

*Diagram: The sum of a stretch is one running total minus another (prefix sums · running totals for 4 numbers)*

+ numbers · 2 · 1 · 3 · 4
+ running total · 0 · 2 · 3 · 6 · 10
+ The total at the end of the stretch is 6. The total just before it starts is 2.
+ 6 - 2 = 4, the sum of the stretch 1, 3.

### Why it works

The running total at a position is the sum of everything up to it. Subtracting the total from just before a stretch removes exactly the items in front of the stretch, and what is left is the stretch itself.

### When to use it

- There are many questions about sums of stretches of the row.
- The question is “how many stretches add up to k” and the numbers can be negative, so a sliding window does not work.

Wording that points to it:

- “Return the **number of subarrays** whose sum **equals k**.”
- “Answer many queries for the **sum between** positions i and j.”
- “Return the product of all the elements **except** the one at each position.”

### How to think about it

1. **Build the running totals once.**
2. **Sum of a stretch = total at its end minus total before its start.**
3. **For “adds up to k”:** at each position ask how many earlier totals equal the current total minus k. Keep the earlier totals in a dict, starting with a total of 0 seen once.

### Code

```python
def count_stretches(nums, k):
    seen = {0: 1}                         # running totals seen so far, and how often
    total = 0                             # the running total up to here
    count = 0
    for x in nums:
        total += x                        # extend the running total
        count += seen.get(total - k, 0)   # each earlier total equal to total - k ends a stretch that sums to k
        seen[total] = seen.get(total, 0) + 1   # remember this total for later positions
    return count
```

### Step by step

On `[2, 1, 3, 4]` with k = 4. `seen` starts with the total 0.

| Number | `total` | It looks for `total - k` | Found in `seen`? | `count` | Totals in `seen` after |
| --- | --- | --- | --- | --- | --- |
| 2 | 2 | -2 | no | 0 | 0, 2 |
| 1 | 3 | -1 | no | 0 | 0, 2, 3 |
| 3 | 6 | 2 | yes, once | 1 | 0, 2, 3, 6 |
| 4 | 10 | 6 | yes, once | 2 | 0, 2, 3, 6, 10 |

Two stretches add up to 4: the stretch 1, 3 and the single number 4.

### Watch out

- Leaving out `{0: 1}`, which misses every subarray that starts at index 0.
- Recording the new total before checking, which counts an empty subarray when k is 0.

* [x] **Subarray Sum Equals K** (LC 560, medium, core): prefix sum with a hash map
* [x] **Product of Array Except Self** (LC 238, medium, core): prefix and suffix products, no division
* [ ] **Range Sum Query, Immutable** (LC 303, easy): build the prefix array once
* [ ] **Find Pivot Index** (LC 724, easy): left sum against total minus left
* [ ] **Contiguous Array** (LC 525, medium): treat 0 as -1, then find the longest zero-sum subarray
* [ ] **Car Pooling** (LC 1094, medium): difference array
* [ ] **Corporate Flight Bookings** (LC 1109, medium): difference array

## 4. Hashing

A dict or a set answers “have I seen this before?” at once. Remember each item as you pass it, and ask the dict instead of searching back through the row. The picture looks for two numbers that add up to 6.

*Diagram: A dict remembers what you have seen, so one pass is enough (hashing · two numbers that add up to 6, found in one pass)*

+ 3 · 2 · 4
+ At 3 it needs 3: not seen yet, so remember 3
+ At 2 it needs 4: not seen yet, so remember 2
+ At 4 it needs 2: seen earlier, so the pair is found

### Why it works

Searching back through a list takes one step per item. A dict finds an item in a single step. By the time you reach the second number of a pair, the first one is already in the dict, so one question finds it.

### When to use it

- You need a matching partner, a duplicate, or a count of how often things appear.
- The order of the input does not help, so sorting or pointers have nothing to work with.

Wording that points to it:

- “Return the **indices of the two numbers** that add up to the target.” The array is not sorted.
- “Does the array **contain a duplicate**?”
- “**Group** the words that are anagrams of each other.”

### How to think about it

1. **What will I need to look up later?** The number itself, its count, or its position.
2. **For each item, first ask the dict** for the thing that would complete it.
3. **Then store the item.** Asking before storing stops an item from pairing with itself.

### Code

```python
def two_sum(nums, target):
    seen = {}                             # number -> its position
    for i, x in enumerate(nums):
        need = target - x                 # the partner that would complete x
        if need in seen:                  # ask before storing
            return [seen[need], i]        # the partner's position, and this one
        seen[x] = i                       # remember x for the numbers that follow
    return []                             # no pair exists
```

### Step by step

On `[3, 2, 4]` with target 6, as in the picture.

| Position | Number | `need` | In `seen`? | What happens |
| --- | --- | --- | --- | --- |
| 0 | 3 | 3 | no | 3 is stored with position 0 |
| 1 | 2 | 4 | no | 2 is stored with position 1 |
| 2 | 4 | 2 | yes, at position 1 | return \[1, 2\] |

At position 0 the number 3 needs another 3. Because the code asks before it stores, the 3 cannot be paired with itself.

### Watch out

- Storing the item before checking, which lets an item pair with itself.
- Using a list as a dict key. Lists cannot be keys; use a tuple or a string.

* [x] **Two Sum** (LC 1, easy, core): complement lookup
* [x] **Group Anagrams** (LC 49, medium, core): group by signature
* [ ] **Contains Duplicate** (LC 217, easy): set
* [ ] **Valid Anagram** (LC 242, easy): compare counts
* [ ] **Top K Frequent Elements** (LC 347, medium): Counter, then a heap or buckets
* [ ] **Longest Consecutive Sequence** (LC 128, medium): set, and only start counting at the start of a run

## 5. Kadane and running best

Walk along the row and keep the best sum of a stretch that ends at the current number. At each number, either extend the previous stretch or start a new one here, whichever is larger.

*Diagram: At each number: extend the stretch, or start again here (largest stretch sum · best sum ending at each of 5 numbers)*

+ numbers · 2 · -5 · 3 · 4 · -1
+ best ending here · 2 · -3 · 3 · 7 · 6
+ At 3 the sum so far was -3, so starting again at 3 beats carrying it on.
+ The largest value in the bottom row, 7, is the answer: the stretch 3, 4.

### Why it works

A stretch that ends at the current number either continues the best stretch ending just before it, or starts fresh at this number. There is no third choice. If the best stretch before it has a negative sum, carrying it along can only lower the total, so starting fresh wins.

### When to use it

- The question asks for the largest sum, or product, of a stretch of neighbouring items.

Wording that points to it:

- “Find the **contiguous subarray** with the **largest sum**.”
- “Find the subarray with the largest **product**.”
- “Find the best single day to buy and a later day to sell.”

### How to think about it

1. **Best ending here = the larger of:** this number alone, or the previous best plus this number.
2. **Keep the largest value seen so far.** That is the answer.
3. **If the previous best is negative, it only hurts,** so start again at this number.

### Code

```python
def max_stretch_sum(nums):
    here = best = nums[0]                 # the best sum ending at the first number
    for x in nums[1:]:
        here = max(x, here + x)           # start again at x, or extend the stretch
        best = max(best, here)            # the largest value seen so far
    return best
```

### Step by step

On `[2, -5, 3, 4, -1]`, as in the picture.

| Number | Extend: `here + x` | Start again: `x` | `here` after | `best` after |
| --- | --- | --- | --- | --- |
| 2 (the start) |  |  | 2 | 2 |
| -5 | -3 | -5 | -3 | 2 |
| 3 | 0 | 3 | 3 | 3 |
| 4 | 7 | 4 | 7 | 7 |
| -1 | 6 | -1 | 6 | 7 |

At the number 3, starting again (3) beats extending (0), so the stretch restarts there. The answer is 7.

### Watch out

- Starting `best` at 0, which gives the wrong answer when every number is negative. Start it at the first item.
- For products, tracking only the maximum. A large negative product becomes the maximum after the next negative number.

* [x] **Best Time to Buy and Sell Stock** (LC 121, easy, core): lowest price so far
* [x] **Maximum Subarray** (LC 53, medium, core): Kadane
* [ ] **Maximum Product Subarray** (LC 152, medium): running max and min
* [ ] **Maximum Sum Circular Subarray** (LC 918, medium): total minus the minimum subarray

## 6. Sorting and intervals

Sort first, and the things that belong together end up next to each other. For intervals, sort by start. Then each interval either overlaps the one before it or begins a new group.

*Diagram: Sorted by start, overlapping intervals sit side by side (merge intervals · 3 intervals become 2)*

+ input
+ merged
+ 1 · 2 · 3 · 6 · 8 · 10
+ 1 to 3 and 2 to 6 overlap, so they merge into 1 to 6. 8 to 10 stays separate.

### Why it works

After sorting by start, an interval can only overlap the one kept most recently. Anything kept earlier ended even sooner. So one comparison per interval is enough, and the whole merge is one pass after the sort.

### When to use it

- The input is a set of intervals, such as meetings or ranges, to merge or to check for overlaps.
- The problem becomes easy once the items are in order.

Wording that points to it:

- “**Merge** all **overlapping intervals**.”
- “Can one person attend **all the meetings**?”
- “What is the smallest number of **meeting rooms** needed?”

### How to think about it

1. **Sort by start.**
2. **Compare each interval with the last one you kept.** If it starts before that one ends, they overlap: stretch the end of the kept one.
3. **Otherwise keep it as a new interval.**

### Code

```python
def merge(intervals):
    intervals.sort()                      # by start
    kept = [intervals[0]]                 # the first one always stays
    for start, end in intervals[1:]:
        last = kept[-1]                   # the interval kept most recently
        if start <= last[1]:              # it starts before the last one ends
            last[1] = max(last[1], end)   # overlap: stretch the end if needed
        else:
            kept.append([start, end])     # no overlap: keep it as a new interval
    return kept
```

### Step by step

On `[[1, 3], [2, 6], [8, 10]]`, as in the picture.

| Interval | Last one kept | Starts before the last one ends? | `kept` after |
| --- | --- | --- | --- |
| \[1, 3\] | none | the first is always kept | \[\[1, 3\]\] |
| \[2, 6\] | \[1, 3\] | yes: 2 is not after 3 | \[\[1, 6\]\] |
| \[8, 10\] | \[1, 6\] | no: 8 is after 6 | \[\[1, 6\], \[8, 10\]\] |

### Watch out

- Setting the merged end to the new interval’s end without taking the larger. `[1, 10]` merged with `[2, 3]` must stay `[1, 10]`.
- Sorting by start for “fewest to remove” problems. Those need sorting by end.

* [x] **Merge Intervals** (LC 56, medium, core): sort by start
* [ ] **Insert Interval** (LC 57, medium): before, overlapping, after
* [ ] **Non-overlapping Intervals** (LC 435, medium): sort by end, greedy
* [ ] **Minimum Number of Arrows to Burst Balloons** (LC 452, medium): sort by end, greedy
* [ ] **Largest Number** (LC 179, medium): compare a + b against b + a. You have notes on this one from InterviewBit.
* [ ] **Kth Largest Element in an Array** (LC 215, medium): min-heap of size k

## 7. Binary search

Binary search finds the spot where the answer changes from no to yes. Each check at the middle rules out half of what is left, so 1,000 items need about 10 checks.

*Diagram: Each check at the middle rules out half of what is left (binary search · finding the first yes in 3 checks)*

+ 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8
+ no (still possible)
+ no (still possible)
+ no (still possible)
+ no (still possible)
+ yes
+ yes
+ yes
+ yes
+ The answers go no, no, then yes, yes
+ Check 4: no. Rule out 1 to 4.
+ Check 6: yes. Rule out 7 and 8.
+ Check 5: yes. Rule out 6.
+ One left: the answer is 5.
+ checked now · ruled out

### Why it works

The answers go no, no, then yes, yes, with a single place where they change. If the middle says yes, that place is here or to the left. If it says no, it is to the right. Either way half of the row is ruled out, so the range shrinks to one position very quickly.

### When to use it

- The input is sorted and you need to find something in it.
- The question asks for the smallest value that works, such as the slowest speed that still finishes on time. Small values fail and large values work, so the answers go no, no, yes, yes.

Wording that points to it:

- “The array is **sorted**. Your solution must run in **O(log n)** time.”
- “Return the **minimum** speed such that she can finish **within h hours**.”
- “A sorted array has been **rotated** at an unknown point.”

### How to think about it

1. **What is the row?** Positions in a sorted array, or the range of possible answers, such as speeds 1 to 11.
2. **What is the yes-or-no question?** One you can answer for a single position: “is this number at least the target?” or “does this speed finish on time?”
3. **Check the middle.** Yes means the answer is here or to the left. No means it is to the right. Repeat until one position is left.

### Code

```python
def first_yes(lo, hi, is_yes):
    while lo < hi:
        mid = (lo + hi) // 2
        if is_yes(mid):
            hi = mid          # yes: the answer is mid or to its left
        else:
            lo = mid + 1      # no: the answer is to its right
    return lo
```

### Step by step

`first_yes(1, 8, is_yes)` on the row in the picture, where positions 5 to 8 answer yes.

| `lo` | `hi` | `mid` | Answer at `mid` | What happens |
| --- | --- | --- | --- | --- |
| 1 | 8 | 4 | no | `lo` becomes 5 |
| 5 | 8 | 6 | yes | `hi` becomes 6 |
| 5 | 6 | 5 | yes | `hi` becomes 5 |
| 5 | 5 |  |  | `lo` equals `hi`: return 5 |

Every problem in this section is this function with a different question:

| Problem | The row | The yes-or-no question |
| --- | --- | --- |
| Find a target in sorted `nums` | Indexes 0 to `len(nums) - 1` | Is `nums[i] >= target`? Afterwards, check that the number found is the target |
| Smallest speed that finishes on time | Speeds 1 to the largest pile | Does this speed finish within the hours allowed? |

### Watch out

- After a yes, use `hi = mid`, not `mid - 1`. The middle may be the answer.
- If nothing says yes, the function returns the last position. Check that one yourself.

### Special case: rotated array

**Rotated array, step by step.** Do not look for the rotation point. At every step, one of the two halves around `mid` is sorted, and a sorted half can be checked with one comparison.

1. If `nums[mid]` is the target, return `mid`.
2. If `nums[lo] <= nums[mid]`, the left half is sorted. Otherwise the right half is sorted.
3. If the target lies inside the sorted half, search that half. If not, search the other half.

```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:                 # left half is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                     # right half is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```

```text
nums = [4, 5, 6, 7, 0, 1, 2], target = 0

lo=0 hi=6 mid=3 value 7   left half [4, 5, 6, 7] is sorted, 0 is not inside   go right
lo=4 hi=6 mid=5 value 1   left half [0, 1] is sorted, 0 is inside             go left
lo=4 hi=4 mid=4 value 0   found, return 4
```

- [x] **Search in Rotated Sorted Array** (LC 33, medium, core): find the sorted half
- [x] **Koko Eating Bananas** (LC 875, medium, core): binary search on the answer
- [ ] **Binary Search** (LC 704, easy): the base template
- [ ] **Find First and Last Position of Element in Sorted Array** (LC 34, medium): lower and upper bound
- [ ] **Find Minimum in Rotated Sorted Array** (LC 153, medium): compare mid with the right end
- [ ] **Capacity To Ship Packages Within D Days** (LC 1011, medium): binary search on the answer

## 8. Monotonic stack and deque

Keep a stack of numbers that are still waiting for their answer. When a new number arrives, it is the answer for every waiting number it beats. Then it joins the waiting stack itself. The picture finds the next bigger number for each number.

*Diagram: A new number answers every smaller number still waiting (monotonic stack · next bigger number for each of 5 numbers)*

+ 2 · 1 · 5 · 3 · 6
+ 2 and 1 are waiting for a bigger number
+ 5 arrives and answers 1 and 2. Now 5 waits
+ 3 arrives. It is not bigger than 5, so it waits too
+ 6 arrives and answers 3 and 5. Now 6 waits
+ Blue: still waiting on the stack. Dashed: already answered.

### Why it works

Every number on the stack is waiting for a bigger one. A bigger arrival removes all the smaller numbers on top, so the stack always runs from large at the bottom to small at the top. That means a new number only has to look at the top, and each number is pushed once and popped at most once.

### When to use it

- For each item you need the nearest bigger or smaller item to its right or left: the next warmer day, the next greater element.

Wording that points to it:

- “For each day, how many days until a **warmer temperature**?”
- “Find the **next greater element** for each number.”
- “Find the largest rectangle in the histogram.”

### How to think about it

1. **What is each item waiting for?** Here: the first bigger number to its right.
2. **When a new item arrives, pop every waiting item it answers** and record the answer.
3. **Push the new item.** Store positions, not values, when the question asks how far away the answer is.

### Code

The code is the Daily Temperatures version: it stores positions, because the question asks how many days away the warmer day is.

```python
def daily_temperatures(temps):
    answer = [0] * len(temps)             # 0 means no warmer day comes
    waiting = []                          # positions of days still waiting for a warmer day
    for i, t in enumerate(temps):
        while waiting and temps[waiting[-1]] < t:   # today is warmer than the day on top
            j = waiting.pop()             # that day has its answer
            answer[j] = i - j             # how many days it waited
        waiting.append(i)                 # today now waits too
    return answer
```

### Step by step

On the temperatures `[2, 1, 5, 3, 6]`, the numbers from the picture. `waiting` holds positions.

| Day `i` | Temperature | Days it answers | `waiting` after | `answer` after |
| --- | --- | --- | --- | --- |
| 0 | 2 | none | \[0\] | \[0, 0, 0, 0, 0\] |
| 1 | 1 | none | \[0, 1\] | \[0, 0, 0, 0, 0\] |
| 2 | 5 | day 1 waited 1 day, day 0 waited 2 days | \[2\] | \[2, 1, 0, 0, 0\] |
| 3 | 3 | none | \[2, 3\] | \[2, 1, 0, 0, 0\] |
| 4 | 6 | day 3 waited 1 day, day 2 waited 2 days | \[4\] | \[2, 1, 2, 1, 0\] |

Day 4 is never answered, so its entry stays 0.

### Watch out

- Storing values on the stack instead of indices. You need indices to measure the distance.
- Using `<=` where the problem needs `<`, which gives wrong answers when temperatures repeat.

* [x] **Daily Temperatures** (LC 739, medium, core): next greater element
* [ ] **Next Greater Element I** (LC 496, easy): stack plus a lookup dict
* [ ] **Sliding Window Maximum** (LC 239, hard): monotonic deque
* [ ] **Largest Rectangle in Histogram** (LC 84, hard): next smaller on both sides

## 9. In-place tricks

When you may not use extra space, the array itself is the storage. Split it into zones with pointers, and swap each item into its zone. The picture is Sort Colors, where the values are 0, 1 and 2.

*Diagram: Pointers split the row into zones that grow as you go (sort colors · 4 zones and 3 pointers)*

+ all 0
+ all 1
+ not looked at yet (highlighted)
+ all 2
+ low · mid · high
+ Look at the item at mid. A 0 is swapped to low, a 2 is swapped to high, and a 1 stays.
+ Each step moves one item out of the middle zone, until that zone is empty.

### Why it works

At every moment, everything left of `low` is known to be 0, everything from `low` up to `mid` is known to be 1, and everything right of `high` is known to be 2. Each step moves one item out of the unknown zone into its zone, so the unknown zone shrinks by one each time and is empty after a single pass.

### When to use it

- The question says “in place” or “constant extra space”.
- You need to split the row into groups, or move some items to one end.

Wording that points to it:

- “Sort the array **in place**.”
- “Use only **constant extra space**.”
- “Move all the zeroes to the end **without making a copy** of the array.”

### How to think about it

1. **What zones should the row end up in?** Here: all 0, then all 1, then all 2.
2. **Keep a pointer at each zone boundary.**
3. **Look at one unknown item at a time** and swap it into its zone, moving that boundary by one.

### Code

```python
def sort_colors(nums):
    low, mid, high = 0, 0, len(nums) - 1  # the three zone boundaries
    while mid <= high:                    # until the unknown zone is empty
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]    # send the 0 to the left zone
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1                      # a 1 is already in the right place
        else:
            nums[mid], nums[high] = nums[high], nums[mid]  # send the 2 to the right zone
            high -= 1                     # mid stays: the item swapped in has not been looked at
```

### Step by step

On `[2, 0, 1, 0]`.

| Step | `nums[mid]` | What happens | `nums` after | `low` | `mid` | `high` |
| --- | --- | --- | --- | --- | --- | --- |
| start |  |  | \[2, 0, 1, 0\] | 0 | 0 | 3 |
| 1 | 2 | swapped with `high`; `high` moves left | \[0, 0, 1, 2\] | 0 | 0 | 2 |
| 2 | 0 | swapped with `low`; `low` and `mid` move right | \[0, 0, 1, 2\] | 1 | 1 | 2 |
| 3 | 0 | swapped with `low`; `low` and `mid` move right | \[0, 0, 1, 2\] | 2 | 2 | 2 |
| 4 | 1 | `mid` moves right | \[0, 0, 1, 2\] | 2 | 3 | 2 |

`mid` has passed `high`, so the unknown zone is empty and the loop ends.

### Watch out

- Moving `mid` after swapping with `high`, which skips an item that was never checked.
- In cyclic sort, swapping with `if` instead of `while`. One swap may bring in another item that is also out of place.

* [x] **Sort Colors** (LC 75, medium, core): Dutch national flag
* [ ] **Missing Number** (LC 268, easy): sum or XOR
* [ ] **Majority Element** (LC 169, easy): majority vote
* [ ] **Find All Numbers Disappeared in an Array** (LC 448, easy): index marking
* [ ] **Rotate Array** (LC 189, medium): three reversals
* [ ] **Find the Duplicate Number** (LC 287, medium): treat values as pointers and find the cycle
* [ ] **Next Permutation** (LC 31, medium): find the pivot from the right, swap, reverse the tail
* [ ] **First Missing Positive** (LC 41, hard): cyclic sort

## 10. Matrix

A matrix is a grid of rows and columns. Most matrix problems are about visiting the cells in a special order, or about where each cell moves to.

*Diagram: A quarter turn is two easy moves (rotate a matrix · 2 by 2 example in 2 moves)*

+ 1
+ 2
+ 3
+ 4
+ start
+ 1
+ 3
+ 2
+ 4
+ flipped over the diagonal
+ 3 🟢
+ 1 🟢
+ 4 🟢
+ 2 🟢
+ rows reversed: a quarter turn

### Why it works

Flipping over the diagonal turns every row into a column. Reversing each row then puts those columns in the order a clockwise turn needs. Each move is easy to write and easy to check, and together they make the turn without a second matrix.

### When to use it

- The input is a grid given as a list of lists, and the question is to rotate it, walk it in a spiral, change whole rows and columns, or search it.

Wording that points to it:

- “**Rotate** the image by 90 degrees, in place.”
- “Return all the elements in **spiral order**.”
- “If a cell is 0, set its whole **row and column** to 0.”

### How to think about it

1. **Write down where one cell (r, c) goes,** or which cell comes next.
2. **Check it by hand on a 2 by 2 example.**
3. **Break a hard move into two easy ones.** A quarter turn is a flip over the diagonal followed by reversing each row.

### Code

```python
def rotate(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):         # only the cells above the diagonal
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]   # swap with the mirror cell
    for row in matrix:
        row.reverse()                     # then reverse each row
```

### Step by step

On the 2 by 2 matrix in the picture.

| Stage | Matrix |
| --- | --- |
| Start | \[\[1, 2\], \[3, 4\]\] |
| After the flip over the diagonal: 2 and 3 swap | \[\[1, 3\], \[2, 4\]\] |
| After reversing each row | \[\[3, 1\], \[4, 2\]\] |

### Watch out

- Leaving out the two `if` checks in steps 4 and 5, which repeats items when a single row or column is left.
- Mixing up the two indices. It is always `matrix[row][col]`.

* [ ] **Spiral Matrix** (LC 54, medium): four boundaries
* [ ] **Rotate Image** (LC 48, medium): transpose and reverse
* [ ] **Set Matrix Zeroes** (LC 73, medium): first row and column as markers
* [ ] **Search a 2D Matrix** (LC 74, medium): binary search over the flattened index
