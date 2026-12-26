class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        L = 0

        while L < len(s):
            R = L
            while s[R] != "#":
                R += 1
            length = int(s[L:R])
            word = s[R + 1: R + 1 + length]
            res.append(word)
            L = R + 1 + length
        return res