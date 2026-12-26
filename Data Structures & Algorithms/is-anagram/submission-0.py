class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        countS = {}
        countT = {}

        for i in s:
            countS[i] = 1 + countS.get(i,0)

        for j in t:
            countT[j] = 1 + countT.get(j,0)

        for k in countS:
            if countS[k] != countT.get(k,0):
                return False
        return True
        