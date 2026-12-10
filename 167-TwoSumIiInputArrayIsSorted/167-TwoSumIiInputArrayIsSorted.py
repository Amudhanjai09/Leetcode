# Last updated: 10/12/2026, 4:46:23 pm
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1
        while right > left:
           if numbers[right]+ numbers[left] == target:
            return left+1,right+1
           elif numbers[left]+numbers[right] > target:
            right -=1
           else:
            left+=1
            
         