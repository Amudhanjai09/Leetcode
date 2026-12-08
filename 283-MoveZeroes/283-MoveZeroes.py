# Last updated: 8/12/2026, 3:17:08 pm
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left = 0
        for right in range(len(nums)):
            if nums[right]!=0:
                nums[left],nums[right]= nums[right],nums[left]
                left+=1
            