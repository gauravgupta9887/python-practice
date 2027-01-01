# class Solution:
#     def canPartition(self, nums: list[int]) -> bool:
        
#         # 3 1 4
#         #   0 1 2 3 4
#         # 0 t f f f f
#         # 3 t f f t f
#         # 1 t t f t 
#         # 4

#         # 1 2 5
#         #   0 1 2 3 4
#         # 0 t f f f f
#         # 1 t t f f f
#         # 2 t t t t f
#         # 5 t t t t 

#         net_sum = sum(nums)
#         if net_sum%2:
#             return False 
        
#         target_sum = net_sum//2

#         rows, cols = len(nums)+1, target_sum+1
#         sums_grid = [[False for _ in range(cols)] for _ in range(rows)]

#         for i in range(rows):
#             sums_grid[i][0] = True

#         for i in range(1, rows):
#             for j in range(1, cols):
#                 if sums_grid[i-1][j] or (j-nums[i-1] >= 0 and sums_grid[i-1][j-nums[i-1]]):
#                         sums_grid[i][j]= True
#         return sums_grid[rows-1][cols-1]

# class Solution:
#     def canPartition(self, nums: list[int]) -> bool:
        
#         # 3 1 4
#         #   0 1 2 3 4
#         # 0 t f f f f
#         # 3 t f f t f
#         # 1 t t f t 
#         # 4

#         # 1 2 5
#         #   0 1 2 3 4
#         # 0 t f f f f
#         # 1 t t f f f
#         # 2 t t t t f
#         # 5 t t t t 

#         net_sum = sum(nums)
#         if net_sum%2:
#             return False 
        
#         target_sum = net_sum//2

#         rows, cols = len(nums)+1, target_sum+1
#         sums_grid = [False for _ in range(cols)]

#         sums_grid[0] = True

#         for i in range(1, rows):
#             new_row = [False for _ in range(cols)]
#             for j in range(1, cols):
#                 if sums_grid[j] or (j-nums[i-1] >= 0 and sums_grid[j-nums[i-1]]):
#                         new_row[j]= True
#             sums_grid = new_row
#         return sums_grid[-1]
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:                        # an odd total cannot be split into two equal halves
            return False
        target = total // 2                       # each half must add up to this
        reach = [False] * (target + 1)            # reach[s]: can some numbers add up to s?
        reach[0] = True                           # taking nothing adds up to 0
        for x in nums:                            # consider one number at a time
            for s in range(target, x - 1, -1):    # from high to low, so x is used at most once
                if reach[s - x]:                  # s - x could be made without x
                    reach[s] = True               # so s can be made by taking x
        return reach[target]