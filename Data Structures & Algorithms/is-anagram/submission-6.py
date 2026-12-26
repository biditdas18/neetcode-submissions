class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        CountS = {}
        CountT = {}

        if len(s) != len(t):
            return False
        
        for i in s:
            CountS[i] = 1 + CountS.get(i,0)
        
        for j in t:
            CountT[j] = 1 + CountT.get(j,0)
        
        for k in CountS:
            if CountS[k] != CountT.get(k,0):
                return False
        return True
        