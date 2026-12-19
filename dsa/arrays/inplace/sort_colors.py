class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        low = 0
        curr = 0
        high = len(nums)-1

        while curr <= high:
            if nums[curr] == 2:
                while high>curr and nums[high]==2:
                    high -= 1
                nums[curr], nums[high] = nums[high], nums[curr]
                high -= 1
            elif nums[curr] == 0:
                while low < curr and nums[low]==0:
                    low += 1
                nums[curr], nums[low] = nums[low], nums[curr]
                low += 1
                curr += 1
            else:
                curr += 1

if __name__ == "__main__":
    solution = Solution()
    print(solution.sortColors([2,0,2,1,1,0]))