# Last updated: 8/12/2026, 3:17:12 pm
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}
        if len(t)!=len(s):
            return False
        for i in s:
            freq[i] = freq.get(i,0)+1
        for j in t:
            if j not in freq:
                return False
            freq[j] = freq.get(j,0)-1
        for value in freq.values():
            if value!=0:
                return False
        return True
            