class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        pdt_so_far = 1
        l = len(nums)
        subarray_pdt = [1]*l 
        for pos in range(0,l-1):
            pdt_so_far *= nums[pos]
            subarray_pdt[pos+1] = pdt_so_far

        pdt_so_far = 1
        for pos in range(l-1, 0, -1):
            pdt_so_far *= nums[pos]
            subarray_pdt[pos-1] *= pdt_so_far

        return subarray_pdt
    

if __name__ == "__main__":
    sol = Solution()
    print(sol.productExceptSelf([1,2,3,4]))