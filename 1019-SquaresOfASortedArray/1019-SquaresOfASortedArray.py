# Last updated: 8/12/2026, 3:16:44 pm
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        result = [0]*len(nums)
        left = 0
        right =len(nums)-1
        pos = len(nums)-1
        while left <= right:
            if abs(nums[left]) > abs(nums[right]):
                result[pos] = nums[left]**2
                left+=1
            else:
                result[pos] = nums[right]**2
                right-=1
            pos-=1
        return result