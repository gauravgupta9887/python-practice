class Solution:
    def maxArea(self, A):
        ans = 0
        low, high  = 0, len(A)-1 
        while low<high:
            ans = max(ans, min(A[low], A[high])*(high-low))
            if A[low] < A[high]:
                low += 1
            else:
                high -= 1
        return ans
        
if __name__ == "__main__":
    A = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    print(Solution().maxArea(A))