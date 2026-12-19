class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        min_price = float('inf')
        ans = 0

        for i in range(1,len(prices)):
            min_price = min(min_price, prices[i-1])
            day_profit = prices[i] - min_price
            ans = max(ans, day_profit)
        
        return ans

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProfit([7,1,5,3,6,4]))