# If prefix[i] is the sum of the first i items, any range sum is prefix[r + 1] - prefix[l] in O(1).
# • With a hash map: storing how often each prefix sum has appeared counts the subarrays that sum to k in O(n), and it works with negative numbers.
# • Prefix and suffix products: the same idea answers "everything except this index".
# • Difference array: to add v to a range many times, do diff[l] += v and diff[r + 1] -= v, then take one prefix pass at the end.