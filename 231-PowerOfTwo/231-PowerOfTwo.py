# Last updated: 11/12/2026, 3:19:34 pm
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 1:
            return True
        if n <=0:
            return False
        if n%2!=0:
            return False
        return self.isPowerOfTwo(n//2)