class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        words = set(wordDict)
        dict_ans = dict()

        def can_segment(string):
            
            if not len(string):
                return True
            if string in dict_ans:
                return dict_ans[string]

            for pos in range(len(string)):
                if string[:pos+1] in words:
                    if can_segment(string[pos+1:]):
                        dict_ans[string] = True
                        return True
            dict_ans[string] = False       
            return False


        
        return can_segment(s)


    def wordBreakLeetCode(self, s: str, wordDict: list[str]) -> bool:
        words = set(wordDict)
        known = {}                                  # start position -> can the rest be broken?

        def can_break(start):
            if start == len(s):                     # nothing left: success
                return True
            if start in known:                      # already worked out
                return known[start]
            known[start] = False                    # assume no until a word works
            for end in range(start + 1, len(s) + 1):
                if s[start:end] in words and can_break(end):   # a word, and the rest breaks too
                    known[start] = True
                    break
            return known[start]

        return can_break(0)