class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        ans = []
        curr = []

        for interval in intervals:
            if curr == []:
                curr = interval
            else:
                if curr[1] < interval[0]:
                    ans.append(curr)
                    curr = interval
                else:
                    curr = [curr[0],max(curr[1],interval[1])]

        if curr:
            ans.append(curr)
        
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.merge([[1,3],[2,6],[8,10],[15,18]]))