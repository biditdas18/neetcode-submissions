class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        res = 0
        L, R = 0, len(people) - 1

        while L <= R:
            remain = limit - people[R]
            res += 1
            R -= 1
            if L <= R and remain >= people[L]:
                L += 1
        return res