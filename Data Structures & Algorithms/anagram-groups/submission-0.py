class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for word in strs:
            sortedkey = "".join(sorted(word))
            res[sortedkey].append(word)

        return list(res.values())

        