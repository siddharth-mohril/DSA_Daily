class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        L,R = 0,0
        hashmap1 = {}
        hashmap2 = {}
        for i in s1:
            hashmap1[i] = hashmap1.get(i, 0) + 1
        while R < len(s2):
            hashmap2[s2[R]] = hashmap2.get(s2[R],0)+ 1
            
            while R-L+1 > len(s1):
                hashmap2[s2[L]] = hashmap2.get(s2[L],0) - 1
                if hashmap2[s2[L]] == 0:
                    del hashmap2[s2[L]]
                L += 1

            if hashmap2 == hashmap1:
                return True
                
            R += 1
        return False

            