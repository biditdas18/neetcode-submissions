class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        for s in range(len(strs[0])):
            for c in range(len(strs)):
                if s == len(strs[c]) or strs[0][s] != strs[c][s]:
                    return res
            res += strs[0][s]
        return res
        