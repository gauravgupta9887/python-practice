class Solution:
	# @param A : string
	# @return an integer
    def lengthOfLongestSubstring(self, A):
        ans = ""
        curr_str = ""
        char_dict = dict()
        
        for pos,ele in enumerate(A):
            if ele in curr_str:
                curr_str = A[char_dict[ele]+1:pos+1]
                char_dict[ele] = pos
            else:
                curr_str += ele
                ans = curr_str if len(curr_str)>len(ans) else ans 
                char_dict[ele] = pos
        
        return len(ans)

if __name__ == "__main__":
    A = "abcabcbb"
    print(Solution().lengthOfLongestSubstring(A))