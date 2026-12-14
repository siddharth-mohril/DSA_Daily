class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = set()
        i = 0
        j = 0
        best = 0
        while j < len(s):

            if s[j] not in res:
                res.add(s[j])
                best = max(best, j-i+1)                 
                j += 1

            else:
                res.remove(s[i])
                i += 1
            

        return best
            
        