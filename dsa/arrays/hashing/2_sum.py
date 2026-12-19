class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        needed_eles = dict()

        for pos,ele in enumerate(nums):
            if target-ele in needed_eles:
                return [needed_eles[target-ele], pos]
            needed_eles[ele] = pos

sol = Solution()
print(sol.twoSum([2,7,11,15], 9))
print(sol.twoSum([3,2,4], 6))
print(sol.twoSum([3,3], 6))