from collections import defaultdict, deque


class Solution:
    def canFinishMySolution(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        dependent_on = defaultdict(set)
        depends_on = defaultdict(set)
        all_courses = set(i for i in range(numCourses))
        for pre in prerequisites:
            dependent_on[pre[1]].add(pre[0])
            depends_on[pre[0]].add(pre[1])
            if pre[0] in all_courses:
                all_courses.remove(pre[0])
            if pre[1] in all_courses:
                all_courses.remove(pre[1])
        course  = deque((set(list(dependent_on)) - set(list(depends_on))).union(set(all_courses)))

        visited = set()

        count = 0
        while course:
            for _ in range(len(course)):
                c = course.popleft()
                visited.add(c)
                count += 1
                for cour in dependent_on[c]:
                    if len(depends_on[cour]-visited) == 0:
                        course.append(cour)
        return True if count>=numCourses else False
                
            
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        unlocks = defaultdict(list)            # course -> courses that wait on it
        waiting = [0] * numCourses             # prerequisites each course still needs
        for course, needed in prerequisites:
            unlocks[needed].append(course)
            waiting[course] += 1

        ready = deque(c for c in range(numCourses) if waiting[c] == 0)
        taken = 0
        while ready:
            c = ready.popleft()
            taken += 1
            for nxt in unlocks[c]:
                waiting[nxt] -= 1
                if waiting[nxt] == 0:
                    ready.append(nxt)
        return taken == numCourses


if __name__=="__main__":
    numCourses = 2
    prerequisites = [[1, 0]]
    print(Solution().canFinish(numCourses, prerequisites))
    numCourses = 20
    prerequisites = [[0,10],[3,18],[5,5],[6,11],[11,14],[13,1],[15,1],[17,4]]
    print(Solution().canFinish(numCourses, prerequisites))
