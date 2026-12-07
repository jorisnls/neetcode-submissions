class Solution:
    def isAnagram(self, s: str, t: str) -> bool: 
        countS = {}
        countT = {}
        for c in s:
            count = countS.get(c, 0) + 1
            countS[c] = count = count + 1
        for d in t:
            count = countT.get(d, 0) + 1
            countT[d] = count = count + 1

        return countS == countT

        