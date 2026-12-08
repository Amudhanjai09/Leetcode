# Last updated: 8/12/2026, 3:16:56 pm
class Solution:
    def findMaxAverage(self, arr: List[int], k: int) -> float:
       left = 0
       max_avg = float('-inf')
       win_avg = 0
       for right in range(len(arr)):
        win_avg+=arr[right]
        if right-left+1 == k:
            max_avg = max(max_avg,win_avg/k)
            win_avg -= arr[left]
            left+=1
       return max_avg