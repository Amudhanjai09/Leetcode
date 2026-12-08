# Last updated: 8/12/2026, 3:15:48 pm
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ")":"(",
            "}":"{",
            "]":"["    
                }
        stack = []
        for val in s:
            if val in pairs:
                if not stack:
                    return False
                if stack[-1] == pairs[val]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(val)
        return len(stack) == 0
             