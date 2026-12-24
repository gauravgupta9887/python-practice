from collections import deque
from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        ans = 0
        i, j = 0, 0
        

        while i <len(grid):
            while j < len(grid[0]):
                if (i,j) in visited or grid[i][j]=="0":
                    j += 1
                else:
                    curr = deque()
                    curr.append((i,j))
                    visited.add((i, j))

                    while curr:
                        curr_i, curr_j = curr.popleft()

                        if curr_j+1 < len(grid[0]) and grid[curr_i][curr_j+1]=="1" and (curr_i,curr_j+1) not in visited:
                            curr.append((curr_i,curr_j+1))
                            visited.add((curr_i, curr_j+1))
                        if curr_i+1 < len(grid) and grid[curr_i+1][curr_j]=="1" and (curr_i+1,curr_j) not in visited:
                            curr.append((curr_i+1,curr_j))
                            visited.add((curr_i+1, curr_j))
                        if curr_j-1 >= 0 and grid[curr_i][curr_j-1]=="1" and (curr_i,curr_j-1) not in visited:
                            curr.append((curr_i,curr_j-1))
                            visited.add((curr_i, curr_j-1))
                        if curr_i-1 >= 0 and grid[curr_i-1][curr_j]=="1" and (curr_i-1,curr_j) not in visited:
                            curr.append((curr_i-1,curr_j))
                            visited.add((curr_i-1, curr_j))
                    ans += 1
                    j += 1
            i += 1
            j = 0

        return ans

    def numIslandsIterative(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "0" or (r, c) in seen:
                    continue
                count += 1                                   # a new island starts here
                queue = deque([(r, c)])
                seen.add((r, c))
                while queue:
                    cr, cc = queue.popleft()
                    for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1" and (nr, nc) not in seen:
                            seen.add((nr, nc))
                            queue.append((nr, nc))
        return count             # ask each neighbour to do the same

if __name__=="__main__":
    grid = [["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]
    print(Solution().numIslands(grid))
    grid1 = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
    print(Solution().numIslands(grid1))
    grid2 = [["1","1","1"],["0","1","0"],["1","1","1"]]
    print(Solution().numIslands(grid2))