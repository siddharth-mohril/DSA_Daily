class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        best = 0
        hashmap = {}
        L = 0
        R = 0
        while R < len(s):
            hashmap[s[R]] = hashmap.get(s[R],0) + 1
            while ( R - L + 1 ) - max(hashmap.values()) > k:
                hashmap[s[L]] = hashmap.get(s[L],0) - 1
                L += 1
            best = max(best, (R-L+1))
            R += 1
        return best 

