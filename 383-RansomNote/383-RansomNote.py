# Last updated: 8/12/2026, 3:17:02 pm
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = {}
        for i in magazine:
            freq[i] = freq.get(i,0)+1
        for j in ransomNote:
            if j not in freq:
                return False
            if freq[j]==0:
                return False
            freq[j] = freq.get(j)-1
        return True