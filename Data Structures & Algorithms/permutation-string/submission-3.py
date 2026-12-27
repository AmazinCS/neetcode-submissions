class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        count = {}

        for c in s1:
            count[c] = 1 + count.get(c, 0)
        
        lettersNeeded = len(count)
        for i in range(len(s2)):
            otherCount = {}
            cur = 0
            for j in range(i, len(s2)):
                otherCount[s2[j]] = 1 + otherCount.get(s2[j], 0)
                if count.get(s2[j], 0) < otherCount[s2[j]]:
                    break
                if count.get(s2[j], 0) == otherCount[s2[j]]:
                    cur += 1
                if cur == lettersNeeded:
                    return True
        return False
