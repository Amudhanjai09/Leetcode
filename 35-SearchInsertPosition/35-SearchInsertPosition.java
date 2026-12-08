// Last updated: 8/12/2026, 3:17:46 pm
class Solution {
    public int searchInsert(int[] nums, int target) {
        for(int i=0;i<nums.length-1;i++)
            if(target>nums[i]&& target<nums[i+1])
            return i+1;
            for(int i=0;i<nums.length;i++)
            if(nums[i]==target||target<nums[i])
            return i;
            return nums.length;
            
    
    }
}