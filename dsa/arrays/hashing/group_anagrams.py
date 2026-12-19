from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ans = []
        ana_dict = defaultdict(list)

        for ele in strs:
            ana_dict[tuple(sorted(ele))].append(ele)

        for key, val in ana_dict.items():
            ans.append(val)

        return ans

if __name__ == "__main__":
    sol = Solution()
    print(sol.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))