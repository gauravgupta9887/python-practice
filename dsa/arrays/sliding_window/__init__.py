# Sliding Window
# Sliding Window is a technique used to solve problems that involve finding the maximum or minimum sum of a subarray of a given size.
# It is a very efficient technique and is used to solve many problems in O(n) time complexity.
# The idea is to maintain a window of size k and slide it over the array to find the maximum or minimum sum of the subarray.
# The window is a subarray of the given array and is defined by the start and end indices.
# The window is slid by one element at a time and the sum of the subarray is updated accordingly.
# A window from left to right grows on the right and shrinks on the left while a running state is kept, so each element enters and leaves once and the whole pass is O(n).
# • Fixed size: add the new item, remove the one that fell out.
# • Variable size: expand right; while the window breaks the rule, shrink from the left; update the answer.
# • Limit: it needs shrinking to move the window toward valid. For sums that means no negative numbers; with negatives, use prefix sums.