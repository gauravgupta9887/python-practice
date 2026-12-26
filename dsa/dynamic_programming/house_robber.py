class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums)<=2:
            return max(nums)

        max_amount = max(nums[0], nums[1])

        for h_no in range(2, len(nums)):
            nums[h_no] += max(nums[h_no-2], nums[h_no-3]) if h_no>2 else nums[h_no-2]
            max_amount = max(nums[h_no], max_amount)
        
        return max_amount
    
    def rob_approach_2(self, nums: list[int]) -> int:

        if len(nums)<=2:
            return max(nums)

        nums[1] = max(nums[0], nums[1])
        for h_no in range(2, len(nums)):
            nums[h_no] = max(nums[h_no] + nums[h_no-2], nums[h_no-1])
                
        return nums[-1]