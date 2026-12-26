class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        CountS = {}
        CountT = {}

        for i in s:
            CountS[i] = 1 + CountS.get(i,0)
        
        for j in t:
            CountT[j] = 1 + CountT.get(j,0)
        
        for k in CountS:
            if len(CountS) != len(CountT):
                return False
            if k not in CountT:
                return False
            elif CountS[k] != CountT[k]:
                return False
            
        return True
        