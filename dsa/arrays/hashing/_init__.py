# A dict or set trades memory for O(1) lookup, which answers "have I seen this", "how many of this" and "which items share a key" in a single pass.
# • Lookup: store what you have seen and check for the complement.
# • Counting: collections.Counter.
# • Grouping: defaultdict(list) keyed by a signature, such as the sorted letters of a word.