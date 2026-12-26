# top down approach

class Solution:
    def climbStairsBottomUp(self, n: int) -> int:
        if n <= 2:
            return n
        two_back, one_back = 1, 2                 # ways to reach step 1 and step 2
        for _ in range(3, n + 1):                 # steps 3, 4, ... n
            two_back, one_back = one_back, two_back + one_back
        return one_back
        
    def climbStairsTopDown(self, n: int) -> int:
        ways = {1: 1, 2: 2}                          # a fresh cache for every call

        def count(i):
            if i in ways:                            # already known
                return ways[i]
            ways[i] = count(i - 1) + count(i - 2)    # the rule
            return ways[i]

        return count(n)
        
            
