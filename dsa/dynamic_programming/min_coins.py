class Solution:

    def coinChange(self, coins: list[int], amount: int) -> int:

        def get_min_coins(amount):

            if amount in coins_count_dict:
                return coins_count_dict[amount]

            min_coins = float("inf")
            for coin in coins:
                coin_needed = 0
                if coin <= amount: 
                    coin_needed = 1 + get_min_coins(amount - coin)
                    min_coins = min(min_coins, coin_needed)
            coins_count_dict[amount] = min_coins 
            return coins_count_dict[amount]
        
        coins_count_dict = {0:0}
        get_min_coins(amount)
        return coins_count_dict[amount] if amount in coins_count_dict else -1

if __name__=="__main__":
    coins = [1, 2, 5]
    amount = 11
    print(Solution().coinChange(coins, amount))