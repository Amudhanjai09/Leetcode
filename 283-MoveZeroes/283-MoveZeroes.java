// Last updated: 8/12/2026, 3:17:16 pm
class Solution {
    public void  moveZeroes(int[] nums) {

        int i=0;
      
        
            for(int j=0;j<nums.length;j++)
            {
                if((nums[j]!=0))
                {
                    int temp=nums[j];
                    nums[j]=nums[i];
                    nums[i]=temp;
                    i++;

                }
                System.out.print(nums[j]);
            }
        

        
    }
}