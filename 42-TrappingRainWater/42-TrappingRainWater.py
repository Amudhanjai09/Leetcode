# Last updated: 10/12/2026, 3:50:24 pm
class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        left_max = [1]*n
        right_max = [1]*n
        left = 0
        right = 0
        water = 0
        for i in range(n):
            left = max(left,height[i])
            left_max[i] = left
        for i in range(n-1,-1,-1):
            right = max(right,height[i])
            right_max[i] = right
        for i in range(n):
            water+=min(right_max[i],left_max[i])-height[i]
        return water

             