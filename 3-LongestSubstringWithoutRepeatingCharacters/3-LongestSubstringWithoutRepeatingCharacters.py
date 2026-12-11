# Last updated: 11/12/2026, 11:11:44 am
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        win_len = 0
        seen = {}
        for right in range(len(s)):
            seen[s[right]] = seen.get(s[right],0)+1
            while seen[s[right]] > 1:
                seen[s[left]]-=1
                left+=1
            win_len = max(win_len,right-left+1)
        return win_len

                
            