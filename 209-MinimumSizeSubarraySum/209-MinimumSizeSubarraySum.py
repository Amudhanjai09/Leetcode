# Last updated: 8/12/2026, 3:17:21 pm
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        currsum = 0
        ans = float('inf')
        for right in range(len(nums)):
            currsum+=nums[right]
            while currsum >= target:
                ans = min(ans,right-left+1)
                currsum-=nums[left]
                left+=1
        return 0 if ans == float('inf') else ans