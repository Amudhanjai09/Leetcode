# Last updated: 10/12/2026, 5:46:52 pm
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_size = float('inf')
        left = 0
        win_total = 0
        for right in range(len(nums)):
            win_total+=nums[right]
            while win_total >=target:
                min_size = min(min_size,right-left+1)
                win_total-=nums[left]
                left+=1
        return 0 if min_size == float('inf') else min_size
