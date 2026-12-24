from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

            curr = deque()
            visited = set()
            fresh = 0
            for i in range(len(grid)):
                for j in range(len(grid[0])):
                    if grid[i][j]==2:
                        visited.add((i,j))
                        curr.append((i,j))
                    elif grid[i][j]==1:
                        fresh += 1
            counter = 0

            while curr:
                infect_flag = False
                for _ in range(len(curr)):
                    i,j = curr.popleft()
                    for x,y in ((-1,0),(1,0),(0,-1),(0,1)):
                        if 0<=i+x<len(grid) and 0<=j+y<len(grid[0]) and (i+x,j+y) not in visited and grid[i+x][j+y]==1:
                            visited.add((i+x,j+y))
                            curr.append((i+x,j+y))
                            infect_flag = True
                            fresh -= 1
                if infect_flag:
                    counter += 1
            

            return counter if fresh==0 else -1