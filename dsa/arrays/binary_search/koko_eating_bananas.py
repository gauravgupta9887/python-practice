from math import ceil
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        if h < len(piles):
            return -1
        elif h == len(piles):
            return max(piles)

        low, high = 1, max(piles)

        while low < high:

            mid = (low+high)//2

            hrs = sum(ceil(val/mid) for val in piles)

            if hrs <= h:
                high = mid
            else:
                low = mid+1

        return low

if __name__ == "__main__":
    sol = Solution()
    print(sol.minEatingSpeed([3,6,7,11], 8))
    print(sol.minEatingSpeed([30,11,23,4,20], 5))
    print(sol.minEatingSpeed([30,11,23,4,20], 6))
    print(sol.minEatingSpeed([312884470], 312884469))