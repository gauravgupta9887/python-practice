# class Solution:

#     def coinChange(self, coins: list[int], amount: int) -> int:

#         def get_min_coins(amount):

#             if amount in coins_count_dict:
#                 return coins_count_dict[amount]

#             min_coins = float("inf")
#             for coin in coins:
#                 coin_needed = 0
#                 if coin <= amount: 
#                     coin_needed = 1 + get_min_coins(amount - coin)
#                     min_coins = min(min_coins, coin_needed)
#             coins_count_dict[amount] = min_coins 
#             return coins_count_dict[amount]
        
#         coins_count_dict = {0:0}
#         get_min_coins(amount)
#         return coins_count_dict[amount] if amount in coins_count_dict else -1


# class Solution:
#     def coinChange(self, coins: list[int], amount: int) -> int:
#         min_coins_dict = {0:0}

#         def min_coins_for_amount(amount):
#             if amount in min_coins_dict:
#                 return min_coins_dict[amount]
            
#             min_coins = amount + 1
#             for coin in coins:
#                 if coin<=amount:
#                     min_coins_for_amount(amount-coin)
#                     if amount-coin in min_coins_dict:
#                         min_coins = min(1+min_coins_dict[amount-coin], min_coins)
#             min_coins_dict[amount] = min_coins if min_coins!=amount+1 else -1
#             return min_coins_dict[amount]

#         return min_coins_for_amount(amount)

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        need = [0] + [float("inf")] * amount          # need[a] = fewest coins for amount a; need[0] = 0
        for a in range(1, amount + 1):                # fill the boxes from amount 1 upward
            for coin in coins:                        # try each coin as the last coin used
                if coin <= a:                         # the coin must fit
                    need[a] = min(need[a], need[a - coin] + 1)   # one coin + the best for the rest
        return need[amount] if need[amount] != float("inf") else -1   # impossible becomes -1

if __name__=="__main__":
    coins = [1, 2, 5]
    amount = 11
    print(Solution().coinChange(coins, amount))