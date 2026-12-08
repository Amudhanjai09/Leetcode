# Last updated: 8/12/2026, 3:16:50 pm
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        winstart = 0
        currsum = 0
        count=0
        for i in range(k):
            currsum+=arr[i]
        if currsum//k>=threshold:
            count+=1
        for i in range(k,len(arr)):
            currsum+=arr[i]-arr[winstart]
            if currsum//k>=threshold:
                count+=1
            winstart+=1 
        return count
            