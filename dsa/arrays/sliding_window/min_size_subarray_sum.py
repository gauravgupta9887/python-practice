class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        low, high = 0, 0
        ans = len(nums) + 1
        
        curr_sum = 0
        while high<len(nums):
            curr_sum = curr_sum + nums[high]
            while low<=high and curr_sum >= target:
                ans = min(ans, high-low+1)
                curr_sum -= nums[low]
                low += 1
            else:
                high += 1

        return ans if ans<=len(nums) else 0

if __name__ == "__main__":
    solution = Solution()
    print(solution.minSubArrayLen(7, [2,3,1,2,4,3]))