# Last updated: 8/12/2026, 3:16:48 pm
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        left = 0
        max_vowel_count = 0
        vowel_count = 0
        vowels = "aeiou"
        for right in range(len(s)):
            if s[right] in vowels:
                vowel_count +=1
            if right-left+1 == k:
                max_vowel_count = max(max_vowel_count,vowel_count)
                if s[left] in vowels:
                    vowel_count-=1
                left+=1
        return max_vowel_count
