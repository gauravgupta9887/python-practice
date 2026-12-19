from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sum_dict= dict()
        ans = 0
        prev_sum = 0
        for pos in range(len(nums)):
            prev_sum += nums[pos]
            if prev_sum == k:
                ans += 1
            if prev_sum-k in sum_dict:
                ans += sum_dict[prev_sum-k]
            if prev_sum in sum_dict:
                sum_dict[prev_sum] += 1
            else:
                sum_dict[prev_sum] = 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    print(sol.subarraySum([1,2,1,2,1], 3))