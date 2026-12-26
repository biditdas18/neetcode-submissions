class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + '#' + s
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        L, R = 0, 0

        while R < len(s):
            while s[R] != '#':
                R += 1
            length = int(s[L:R])
            L = R + 1
            R = L + length
            word = s[L:R]
            res.append(word)
            L = R
        return res




