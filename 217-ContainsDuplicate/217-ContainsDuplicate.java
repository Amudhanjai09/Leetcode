// Last updated: 8/12/2026, 3:17:25 pm
class Solution {
    public boolean containsDuplicate(int[] nums) {
       Arrays.sort(nums);
       for(int i=0;i<nums.length-1;i++)
       if(nums[i]==nums[i+1])
       return true;
       return false;
    }
}