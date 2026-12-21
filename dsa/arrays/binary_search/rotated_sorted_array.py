class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1

        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid

            # One side of mid is always sorted. Search there only if target is inside it.
            if nums[low] <= nums[mid]:
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1
            else:
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1

        return -1


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([1, 3], 0, -1),
        ([1, 3], 1, 0),
        ([1, 3], 3, 1),
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([4, 5, 6, 7, 0, 1, 2], 5, 1),
        ([1], 1, 0),
        ([1], 0, -1),
        ([3, 1], 1, 1),
        ([5, 1, 3], 3, 2),
    ]
    for nums, target, expected in cases:
        got = sol.search(nums, target)
        assert got == expected, (nums, target, got, expected)
    print("ok")
