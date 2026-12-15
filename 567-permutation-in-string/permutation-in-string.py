class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hashmap1 = {}
        hashmap2 = {}
        L,R = 0,0
        for i in s1:
            hashmap1[i] = hashmap1.get(i,0) + 1

        while R < len(s2):

            hashmap2[s2[R]] = hashmap2.get(s2[R],0) + 1

            if (R - L + 1) > len(s1):
                hashmap2[s2[L]] = hashmap2.get(s2[L],0) - 1
                if hashmap2[s2[L]] == 0:
                    del hashmap2[s2[L]]
                L += 1

            if hashmap1 == hashmap2:
                return True

            R += 1
        

        return False
            
            
# before loop: hashmap2 = {}
# each pass:
#   1. add s[R] to hashmap2                      (letter joins)
#   2. if window length (R - L + 1) > len(s1):    (window too big)
#         take s[L] out of hashmap2, L += 1       (letter leaves)
#   3. if hashmap1 == hashmap2: return True
#   4. R += 1
