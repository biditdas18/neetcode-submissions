class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        CountS1, CountS2 = [0] * 26, [0] * 26

        for i in range(len(s1)):
            CountS1[ord(s1[i]) - ord('a')] += 1
            CountS2[ord(s2[i]) - ord('a')] += 1

        matches = 0
        for j in range(26):
            if CountS1[j] == CountS2[j]:
                matches += 1
        L = 0
        for R in range(len(s1),len(s2)):
            if matches == 26:
                return True
            
            index = ord(s2[R]) - ord('a')
            CountS2[index] += 1
            if CountS1[index] == CountS2[index]:
                matches += 1
            elif CountS1[index] + 1 == CountS2[index]:
                matches -= 1
            
            index = ord(s2[L]) - ord('a')
            CountS2[index] -= 1
            if CountS1[index] == CountS2[index]:
                matches += 1
            elif CountS1[index] - 1 == CountS2[index]:
                matches -= 1
            L += 1
        return matches == 26
            

            



        