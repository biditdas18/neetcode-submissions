class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = ""
        L, R = 0,0
        while L <= len(word1) or R <= len(word2):
            if L < len(word1):
                res += word1[L]
            if R < len(word2):
                res += word2[R]

            L, R = L + 1, R + 1
        return res