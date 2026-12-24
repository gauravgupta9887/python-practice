from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        
        after = [[] for _ in range(numCourses)]
        waiting = [0]*numCourses

        for course, needed in prerequisites:
            after[needed].append(course)
            waiting[course] += 1
        
        queue = deque(c for c in range(numCourses) if waiting[c]==0)
        order = []
        while queue:
            c = queue.popleft()
            order.append(c)
            for nxt in after[c]:
                waiting[nxt]-=1
                if waiting[nxt]==0:
                    queue.append(nxt)
        
        return order if len(order)==numCourses else []

if __name__=="__main__":
    numCourses = 2
    prerequisites = [[1, 0]]
    print(Solution().findOrder(numCourses, prerequisites))