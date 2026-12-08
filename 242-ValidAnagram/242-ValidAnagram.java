// Last updated: 8/12/2026, 3:17:19 pm
class Solution {
    public boolean isAnagram(String s, String t) {
    char str1[]=s.toCharArray();
    char str2[]=t.toCharArray();
    Arrays.sort(str1);
    Arrays.sort(str2);
    if(Arrays.toString(str1).equalsIgnoreCase(Arrays.toString(str2)))
    return true;
    else
    return false;
    }
}