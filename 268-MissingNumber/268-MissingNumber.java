// Last updated: 8/12/2026, 3:17:10 pm
class Solution {
    public int missingNumber(int[] nums) {
     int value=(nums.length*(nums.length+1))/2;
     int sum=0;
     for(int i=0;i<nums.length;i++)
        sum+=nums[i];
        return value-sum;
    }
}