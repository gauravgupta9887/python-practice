class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = [0]*len(temperatures)

        temp_stack = []

        for pos,temp in enumerate(temperatures):

            while temp_stack and temperatures[temp_stack[-1]] < temp:
                j = temp_stack.pop()
                ans[j] = pos - j
            
            temp_stack.append(pos)

        return ans


if __name__=="__main__":
    ans = Solution().dailyTemperatures([73,74,75,71,69,72,76,73])
    print(ans)
