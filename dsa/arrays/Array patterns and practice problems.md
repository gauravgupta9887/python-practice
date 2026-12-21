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

Two indices move through the array under a rule, which turns an O(n²) pair search into O(n).

- **Opposite ends:** on sorted input, start at both ends and move the side that brings the sum closer to the target.
- **Slow and fast:** for in-place filtering, `fast` scans and `slow` marks where the next kept item goes.
- **Two arrays:** one pointer in each, as in a merge.

### How to spot it

- The array is sorted, or you are allowed to sort it first.
- You need a pair or a triplet that hits a target, or you must rearrange items without a second array.
- The obvious answer would be two nested loops over the same array.

### How to solve it

1. Pick the form. For pairs in sorted data, use opposite ends. For filtering in place, use slow and fast.
2. Opposite ends: put `lo` at the first index and `hi` at the last, and add the two values.
3. If the sum is too small, move `lo` right, because only a bigger left value can help. If it is too big, move `hi` left.
4. Stop when the pointers meet. Every step rules out one item for good, which is why one pass is enough.

### Worked example

Find two numbers that add up to 15.

```text
nums:   1    2    4    7   11   15
        lo                       hi    1 + 15 = 16   too big     hi moves left
        lo                  hi         1 + 11 = 12   too small   lo moves right
             lo             hi         2 + 11 = 13   too small   lo moves right
                  lo        hi         4 + 11 = 15   found
```

### Common mistakes

- Using opposite ends on data that is not sorted.
- In 3Sum, not skipping repeated values, which returns the same triplet twice.

```python
def two_sum_sorted(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return lo, hi
        if s < target:
            lo += 1
        else:
            hi -= 1
    return None

def move_zeroes(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
```

- [x] **Two Sum II, Input Array Is Sorted** (LC 167, medium, core): opposite ends
- [x] **3Sum** (LC 15, medium, core): sort, fix one number, two pointers on the rest, skip duplicates
- [x] **Container With Most Water** (LC 11, medium, core): always move the shorter side
- [ ] **Move Zeroes** (LC 283, easy): slow and fast
- [ ] **Remove Duplicates from Sorted Array** (LC 26, easy): slow and fast
- [ ] **Merge Sorted Array** (LC 88, easy): fill from the back
- [ ] **Trapping Rain Water** (LC 42, hard): two pointers with a running maximum on each side

## 2. Sliding window

A window from `left` to `right` grows on the right and shrinks on the left while a running state is kept, so each element enters and leaves once and the whole pass is O(n).

- **Fixed size:** add the new item, remove the one that fell out.
- **Variable size:** expand right; while the window breaks the rule, shrink from the left; update the answer.
- **Limit:** it needs shrinking to move the window toward valid. For sums that means no negative numbers; with negatives, use prefix sums.

### How to spot it

- The answer is a contiguous stretch: a subarray or a substring.
- The question says longest, shortest, or “at most k” of something.
- You can keep the rule up to date with a running value, such as a sum or a count of each character.
- For sum rules, every number is zero or positive. If negatives are allowed, this pattern is wrong; use prefix sums.

### How to solve it

1. Choose what the window remembers: a sum, a set, or counts.
2. Move `right` one step and add that item to what the window remembers.
3. While the window breaks the rule, remove the item at `left` and move `left` right.
4. Record the answer. For the longest window, record after step 3. For the shortest, record inside step 3 while the window is still valid.

### Worked example

Longest substring without a repeated character in `abcab`.

```text
s = a b c a b

right=0   window "a"      no repeat                          best 1
right=1   window "ab"     no repeat                          best 2
right=2   window "abc"    no repeat                          best 3
right=3   'a' repeats     left jumps past the first 'a'
          window "bca"                                       best 3
right=4   'b' repeats     left jumps past the first 'b'
          window "cab"                                       best 3
```

### Common mistakes

- Using it for sums when the numbers can be negative.
- Recording the answer in the wrong place, before the window is valid again.

```python
def longest_unique(s):
    last = {}                      # char -> last index seen
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

def min_len_sum_at_least(nums, target):   # positive numbers only
    left = total = 0
    best = float("inf")
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float("inf") else best
```

- [x] **Longest Substring Without Repeating Characters** (LC 3, medium, core): variable window with last-seen index
- [x] **Minimum Size Subarray Sum** (LC 209, medium, core): shrink while the window is valid
- [ ] **Maximum Average Subarray I** (LC 643, easy): fixed window
- [ ] **Max Consecutive Ones III** (LC 1004, medium): at most k zeros in the window
- [ ] **Longest Repeating Character Replacement** (LC 424, medium): window length minus most frequent count
- [ ] **Permutation in String** (LC 567, medium): fixed window with character counts
- [ ] **Fruit Into Baskets** (LC 904, medium): at most two distinct values
- [ ] **Minimum Window Substring** (LC 76, hard): counts of what is still needed

## 3. Prefix sums and difference arrays

If `prefix[i]` is the sum of the first `i` items, any range sum is `prefix[r + 1] - prefix[l]` in O(1).

- **With a hash map:** storing how often each prefix sum has appeared counts the subarrays that sum to k in O(n), and it works with negative numbers.
- **Prefix and suffix products:** the same idea answers "everything except this index".
- **Difference array:** to add v to a range many times, do `diff[l] += v` and `diff[r + 1] -= v`, then take one prefix pass at the end.

### How to spot it

- The sum of a range is asked for many times.
- You must count or find subarrays whose sum is k, and the numbers can be negative.
- The question asks for “everything except index i”.

### How to solve it

These steps are for “count the subarrays that sum to k”.

1. Walk the array once, keeping a running total.
2. A subarray ending at the current item sums to k exactly when some earlier running total equals `total - k`.
3. Keep a dict of how many times each running total has appeared. Start it as `{0: 1}`, because a total of 0 exists before the first item.
4. At each item: update the total, add `seen[total - k]` to the count, then record the new total in the dict.

### Worked example

`nums = [1, 2, 3, -3, 3]`, `k = 3`. The dict starts as `{0: 1}`.

| Item | Total so far | Need (total - k) | Seen before? | Count |
| --- | --- | --- | --- | --- |
| 1 | 1 | -2 | no | 0 |
| 2 | 3 | 0 | once | 1 |
| 3 | 6 | 3 | once | 2 |
| -3 | 3 | 0 | once | 3 |
| 3 | 6 | 3 | twice | 5 |

The answer is 5. A sliding window fails on this input: after `[1, 2, 3]` the sum is 6, so the window shrinks, and it never sees that adding -3 brings `[1, 2, 3, -3]` back to 3.

### Common mistakes

- Leaving out `{0: 1}`, which misses every subarray that starts at index 0.
- Recording the new total before checking, which counts an empty subarray when k is 0.

```python
def subarray_sum_equals_k(nums, k):
    count = total = 0
    seen = {0: 1}                  # prefix sum -> times seen
    for x in nums:
        total += x
        count += seen.get(total - k, 0)
        seen[total] = seen.get(total, 0) + 1
    return count
```

- [x] **Subarray Sum Equals K** (LC 560, medium, core): prefix sum with a hash map
- [x] **Product of Array Except Self** (LC 238, medium, core): prefix and suffix products, no division
- [ ] **Range Sum Query, Immutable** (LC 303, easy): build the prefix array once
- [ ] **Find Pivot Index** (LC 724, easy): left sum against total minus left
- [ ] **Contiguous Array** (LC 525, medium): treat 0 as -1, then find the longest zero-sum subarray
- [ ] **Car Pooling** (LC 1094, medium): difference array
- [ ] **Corporate Flight Bookings** (LC 1109, medium): difference array

## 4. Hashing

A dict or set trades memory for O(1) lookup, which answers "have I seen this", "how many of this" and "which items share a key" in a single pass.

- **Lookup:** store what you have seen and check for the complement.
- **Counting:** `collections.Counter`.
- **Grouping:** `defaultdict(list)` keyed by a signature, such as the sorted letters of a word.

### How to spot it

- You need to know whether something has appeared before, and the array is not sorted.
- The question wants original positions, so sorting would lose the answer.
- You are counting how often things appear, or grouping items that are the same under some rule.

### How to solve it

1. Ask what you would want to look up instantly: the missing partner, a count, or a group.
2. Make that the dict key.
3. Walk the array once. At each item, check the dict first, then store the item.

### Worked example

Two Sum on `nums = [3, 8, 5, 1]`, `target = 6`. The dict maps a value to its index.

| Index | Value | Partner needed | Dict before this step | What happens |
| --- | --- | --- | --- | --- |
| 0 | 3 | 3 | empty | store 3 at index 0 |
| 1 | 8 | -2 | 3 | store 8 at index 1 |
| 2 | 5 | 1 | 3, 8 | store 5 at index 2 |
| 3 | 1 | 5 | 3, 8, 5 | 5 is there at index 2, so the answer is (2, 3) |

At index 0 the partner needed is 3 itself. Checking before storing is what stops 3 from pairing with itself.

### Common mistakes

- Storing the item before checking, which lets an item pair with itself.
- Using a list as a dict key. Lists cannot be keys; use a tuple or a string.

```python
from collections import defaultdict

def two_sum(nums, target):
    seen = {}                      # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())
```

- [x] **Two Sum** (LC 1, easy, core): complement lookup
- [x] **Group Anagrams** (LC 49, medium, core): group by signature
- [ ] **Contains Duplicate** (LC 217, easy): set
- [ ] **Valid Anagram** (LC 242, easy): compare counts
- [ ] **Top K Frequent Elements** (LC 347, medium): Counter, then a heap or buckets
- [ ] **Longest Consecutive Sequence** (LC 128, medium): set, and only start counting at the start of a run

## 5. Kadane and running best

Keep the best answer that ends at the current index, and at each step either extend it or start fresh: one pass, O(n) time, O(1) space.

- **Maximum subarray:** `cur = max(x, cur + x)`.
- **Stock, one transaction:** track the lowest price so far and the best profit against it.
- **Products:** track both the largest and the smallest product, because a negative number swaps them.

### How to spot it

- The question asks for the largest or smallest sum or product of a contiguous subarray.
- Or it is “buy once, sell once later, best profit”.
- The best answer ending at one index depends only on the best answer ending at the index before it.

### How to solve it

1. Let `cur` be the best sum of a subarray that ends exactly at the current item.
2. At each item there are two choices: extend the previous subarray (`cur + x`) or start a new one at this item (`x`). Take the larger.
3. Keep `best`, the largest `cur` seen so far. That is the answer.

### Worked example

`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| Item | cur = max(item, cur + item) | best |
| --- | --- | --- |
| -2 | -2 | -2 |
| 1 | max(1, -1) = 1 | 1 |
| -3 | max(-3, -2) = -2 | 1 |
| 4 | max(4, 2) = 4 | 4 |
| -1 | max(-1, 3) = 3 | 4 |
| 2 | max(2, 5) = 5 | 5 |
| 1 | max(1, 6) = 6 | 6 |
| -5 | max(-5, 1) = 1 | 6 |
| 4 | max(4, 5) = 5 | 6 |

The answer is 6, from the subarray `[4, -1, 2, 1]`. At the item 4, starting fresh beat extending, which is the whole idea: drop a prefix once it drags the sum down.

### Common mistakes

- Starting `best` at 0, which gives the wrong answer when every number is negative. Start it at the first item.
- For products, tracking only the maximum. A large negative product becomes the maximum after the next negative number.

```python
def max_subarray(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best
```

- [x] **Best Time to Buy and Sell Stock** (LC 121, easy, core): lowest price so far
- [x] **Maximum Subarray** (LC 53, medium, core): Kadane
- [ ] **Maximum Product Subarray** (LC 152, medium): running max and min
- [ ] **Maximum Sum Circular Subarray** (LC 918, medium): total minus the minimum subarray

## 6. Sorting and intervals

Sorting first, at O(n log n), often turns a hard problem into a single pass.

- **Merging intervals:** sort by start, then extend the last merged interval or open a new one.
- **Choosing intervals:** sort by end and take greedily; the earliest finisher leaves the most room.
- **Custom order:** pass a `key`, or `functools.cmp_to_key` when the order depends on pairs.
- **Kth largest:** a heap of size k, without sorting everything.

### How to spot it

- The input is a list of `[start, end]` pairs.
- The question uses words like overlap, merge, meeting rooms, or “fewest to remove”.
- More generally: the input order does not matter, and sorted neighbours would be easy to compare.

### How to solve it

These steps are for merging intervals.

1. Sort the intervals by start.
2. Keep a result list, and look only at its last interval.
3. If the next interval starts at or before that last end, they overlap: stretch the last end to the larger of the two ends.
4. Otherwise there is a gap: append the next interval as a new one.

### Worked example

`[[1, 3], [8, 10], [2, 6], [15, 18]]`, which sorts to `[1, 3], [2, 6], [8, 10], [15, 18]`.

```text
1---3
  2-------6                    2 <= 3     overlap   merged becomes [1, 6]
              8---10           8 > 6      gap       result: [1, 6] [8, 10]
                       15--18  15 > 10    gap       result: [1, 6] [8, 10] [15, 18]
```

### Common mistakes

- Setting the merged end to the new interval’s end without taking the larger. `[1, 10]` merged with `[2, 3]` must stay `[1, 10]`.
- Sorting by start for “fewest to remove” problems. Those need sorting by end.

```python
def merge_intervals(intervals):
    intervals.sort(key=lambda iv: iv[0])
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

- [x] **Merge Intervals** (LC 56, medium, core): sort by start
- [ ] **Insert Interval** (LC 57, medium): before, overlapping, after
- [ ] **Non-overlapping Intervals** (LC 435, medium): sort by end, greedy
- [ ] **Minimum Number of Arrows to Burst Balloons** (LC 452, medium): sort by end, greedy
- [ ] **Largest Number** (LC 179, medium): compare a + b against b + a. You have notes on this one from InterviewBit.
- [ ] **Kth Largest Element in an Array** (LC 215, medium): min-heap of size k

## 7. Binary search

Binary search finds the spot where the answer changes from no to yes. Each check at the middle rules out half of what is left, so 1,000 items need about 10 checks.

*Diagram: Each check at the middle rules out half of what is left (binary search · finding the first yes in 3 checks)*

### When to use it

- The input is sorted and you need to find something in it.
- The question asks for the smallest value that works, such as the slowest speed that still finishes on time. Small values fail and large values work, so the answers go no, no, yes, yes.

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

A stack of indices whose values stay in increasing or decreasing order answers "next greater or smaller element" in O(n), because each index is pushed and popped once.

- **Stack:** when the new value breaks the order, pop; the popped index has just found its answer.
- **Deque:** the same idea for a sliding window, dropping indices that left the window from the front and smaller values from the back.

### How to spot it

- For every item, you need the next or previous item that is greater or smaller.
- The question reads like “how many days until a warmer one” or asks for areas in a histogram.
- The obvious answer scans to the right from every index, which is O(n²).

### How to solve it

1. The stack holds indices that have not found their answer yet.
2. For each new item: while it beats the item at the top of the stack, pop that index. The new item is its answer.
3. Push the new index.
4. Whatever is left on the stack at the end has no answer.

### Worked example

Daily Temperatures on `[73, 74, 75, 71, 69, 72, 76, 73]`.

| Index | Temp | Popped, with its wait | Stack after |
| --- | --- | --- | --- |
| 0 | 73 | none | 0 |
| 1 | 74 | index 0 waits 1 day | 1 |
| 2 | 75 | index 1 waits 1 day | 2 |
| 3 | 71 | none | 2, 3 |
| 4 | 69 | none | 2, 3, 4 |
| 5 | 72 | index 4 waits 1 day, index 3 waits 2 days | 2, 5 |
| 6 | 76 | index 5 waits 1 day, index 2 waits 4 days | 6 |
| 7 | 73 | none | 6, 7 |

The answer is `[1, 1, 4, 2, 1, 1, 0, 0]`. Indices 6 and 7 stay on the stack, so they get 0.

### Common mistakes

- Storing values on the stack instead of indices. You need indices to measure the distance.
- Using `<=` where the problem needs `<`, which gives wrong answers when temperatures repeat.

```python
def daily_temperatures(temps):
    answer = [0] * len(temps)
    stack = []                     # indices still waiting for a warmer day
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer
```

- [x] **Daily Temperatures** (LC 739, medium, core): next greater element
- [ ] **Next Greater Element I** (LC 496, easy): stack plus a lookup dict
- [ ] **Sliding Window Maximum** (LC 239, hard): monotonic deque
- [ ] **Largest Rectangle in Histogram** (LC 84, hard): next smaller on both sides

## 9. In-place tricks

When the values lie in 1..n or the task demands O(1) extra space, the array itself is the storage.

- **Cyclic sort:** swap each value v to index v - 1; afterwards any index holding the wrong value reveals a missing or duplicate number.
- **Index marking:** negate the value at index v - 1 to record that v was seen.
- **Dutch national flag:** three pointers split the array into three groups in one pass.
- **Rotation by reversal:** reverse the whole array, then the first k items, then the rest.
- **Majority vote:** keep one candidate and a counter that rises on a match and falls otherwise.

### How to spot it

- The question says “in place” or “O(1) extra space”.
- The values lie in 1..n or 0..n, so a value can point at an index.
- There are only two or three distinct values to put in order.

### How to solve it

These steps are for Sort Colors, the Dutch national flag.

1. Keep three pointers. Everything left of `low` is 0, everything right of `high` is 2, and `mid` is the item being looked at.
2. If the item is 0: swap it with the item at `low`, then move both `low` and `mid` right.
3. If the item is 1: it is already in the middle region, so move `mid` right.
4. If the item is 2: swap it with the item at `high` and move `high` left. Do not move `mid`, because the item swapped in has not been looked at yet.
5. Stop when `mid` passes `high`.

### Worked example

`nums = [2, 0, 1, 0]`

| low | mid | high | Item at mid | Action | Array after |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 3 | 2 | swap with high, high moves left | 0, 0, 1, 2 |
| 0 | 0 | 2 | 0 | swap with low, both move right | 0, 0, 1, 2 |
| 1 | 1 | 2 | 0 | swap with low, both move right | 0, 0, 1, 2 |
| 2 | 2 | 2 | 1 | mid moves right | 0, 0, 1, 2 |

Now `mid` is 3 and `high` is 2, so the loop stops with `[0, 0, 1, 2]`.

### Common mistakes

- Moving `mid` after swapping with `high`, which skips an item that was never checked.
- In cyclic sort, swapping with `if` instead of `while`. One swap may bring in another item that is also out of place.

```python
def sort_colors(nums):             # 0s, 1s and 2s in one pass
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
```

- [x] **Sort Colors** (LC 75, medium, core): Dutch national flag
- [ ] **Missing Number** (LC 268, easy): sum or XOR
- [ ] **Majority Element** (LC 169, easy): majority vote
- [ ] **Find All Numbers Disappeared in an Array** (LC 448, easy): index marking
- [ ] **Rotate Array** (LC 189, medium): three reversals
- [ ] **Find the Duplicate Number** (LC 287, medium): treat values as pointers and find the cycle
- [ ] **Next Permutation** (LC 31, medium): find the pivot from the right, swap, reverse the tail
- [ ] **First Missing Positive** (LC 41, hard): cyclic sort

## 10. Matrix

A matrix is an array of arrays, and most questions come down to careful index bookkeeping. None of these is in the core set; do them after the nine patterns above.

- **Spiral:** keep top, bottom, left and right boundaries and shrink one after each side.
- **Rotate 90 degrees clockwise:** transpose, then reverse each row.
- **Sorted matrix as one list:** index i maps to row `i // cols` and column `i % cols`, so plain binary search works.
- **O(1) space markers:** use the first row and first column to record which rows and columns to change.

### How to spot it

- The input is a grid, a list of rows.
- The question uses words like spiral, rotate, diagonal, or says the rows and columns are sorted.

### How to solve it

These steps are for walking a matrix in spiral order.

1. Keep four boundaries: `top`, `bottom`, `left` and `right`.
2. Walk the top row left to right, then move `top` down.
3. Walk the right column top to bottom, then move `right` left.
4. If `top <= bottom`, walk the bottom row right to left, then move `bottom` up.
5. If `left <= right`, walk the left column bottom to top, then move `left` right.
6. Repeat while `top <= bottom` and `left <= right`.

### Worked example

```text
1 2 3
4 5 6
7 8 9

top row         1 2 3     top becomes 1
right column    6 9       right becomes 1
bottom row      8 7       bottom becomes 1
left column     4         left becomes 1
top row         5         top becomes 2, loop ends

result: 1 2 3 6 9 8 7 4 5
```

### Common mistakes

- Leaving out the two `if` checks in steps 4 and 5, which repeats items when a single row or column is left.
- Mixing up the two indices. It is always `matrix[row][col]`.

```python
def rotate(matrix):                # 90 degrees clockwise, in place
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
```

- [ ] **Spiral Matrix** (LC 54, medium): four boundaries
- [ ] **Rotate Image** (LC 48, medium): transpose and reverse
- [ ] **Set Matrix Zeroes** (LC 73, medium): first row and column as markers
- [ ] **Search a 2D Matrix** (LC 74, medium): binary search over the flattened index
