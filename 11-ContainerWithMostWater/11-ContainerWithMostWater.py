# Last updated: 10/12/2026, 2:59:59 pm
class Solution:
    def maxArea(self, height: list[int]) -> int:
        right = len(height)-1
        left = 0
        area = 0
        while left < right:
            width = right - left
            min_height = min(height[right],height[left])
            area = max(area,min_height*width)
            if height[left] < height[right]:
                left +=1
            else:
                right -=1
        return area