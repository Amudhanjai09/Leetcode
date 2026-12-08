# Last updated: 8/12/2026, 3:17:44 pm
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = [word]
            else:
                groups[key].append(word)
        return list(groups.values())