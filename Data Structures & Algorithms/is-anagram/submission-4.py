class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS = {}
        countT = {}

        if len(s) != len(t):
            return False

        for k in s:
            countS[k] = 1 + countS.get(k,0)

        for k in t:
            countT[k] = 1 + countT.get(k,0)
        
        for k in countS:
            if k not in countT or countS[k] != countT[k]:
                return False
        return True
        