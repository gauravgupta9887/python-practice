class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:

        best_len = dict()

        for num in nums:
            best = 1
            for n, ln in best_len.items():
                if n<num:
                    best = max(best, 1+ln)
            best_len[num] = best
        
        return max(best_len.values())

if __name__=="__main__":
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    print(Solution().lengthOfLIS(nums))