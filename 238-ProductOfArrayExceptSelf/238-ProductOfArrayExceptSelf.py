# Last updated: 9/12/2026, 11:40:31 pm
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1]*n
        left_prod = 1
        for i in range(n):
            result[i] = left_prod
            left_prod*=nums[i]
        right_prod = 1
        for i in range(n-1,-1,-1):
            result[i] *= right_prod
            right_prod*=nums[i]
        return result