// Last updated: 8/12/2026, 3:17:00 pm
class Solution {
    public int thirdMax(int[] nums) {
       Arrays.sort(nums);
    LinkedHashSet <Integer> ls=new <Integer> LinkedHashSet();
    for(int each:nums)
    ls.add(each);
    Integer[] integer = ls.toArray(new Integer[0]);
    int [] num= new int[integer.length];
    int i=0;
    for(int each:integer)
    	num[i++]=each;
    if(num.length>=3)
    return num[num.length-3];
    return num[num.length-1];
    }
}