# Last updated: 11/12/2026, 2:55:45 pm
class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0
        elif n ==1:
            return 1
        return self.fib(n-1)+self.fib(n-2)