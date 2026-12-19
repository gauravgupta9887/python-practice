class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        start, end =0, 0
        max_sum = -float("inf")
        sum_so_far = 0

        for i in range(len(nums)):
            sum_so_far += nums[i]

                        
            if sum_so_far > max_sum:
                max_sum = sum_so_far

            if sum_so_far <= 0:
                start = i+1
                sum_so_far = 0
            else:
                end = i
    
        return max_sum

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))