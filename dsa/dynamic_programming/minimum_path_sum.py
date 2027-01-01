class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        ans_row = []
        sum_so_far = 0
        for ele in grid[0]:
            sum_so_far += ele
            ans_row.append(sum_so_far)

        for row in range(1, len(grid)):
            new_row = [0]*len(grid[0])
            for col in range(len(grid[0])):
                if col==0:
                    new_row[col] = ans_row[col] + grid[row][col]
                else:
                    new_row[col] = min(ans_row[col], new_row[col-1])+grid[row][col]
            ans_row = new_row
        
        return ans_row[-1]