# Last updated: 10/12/2026, 5:33:34 pm
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def reverse(nums,left,right):
            while left < right:
                nums[left],nums[right] = nums[right],nums[left]
                left+=1
                right-=1
            return nums
        if k > len(nums):
            k%=len(nums)
        nums = reverse(nums,0,len(nums)-1)
        nums = reverse(nums,0,k-1)
        nums = reverse(nums,k,len(nums)-1)

        