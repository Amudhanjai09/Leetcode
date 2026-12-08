# Last updated: 8/12/2026, 3:18:04 pm
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       freq = {}
       for i in range(len(nums)):
            total = target - nums[i]
            if total in freq:
                return [freq[total],i]
            freq[nums[i]] = i
