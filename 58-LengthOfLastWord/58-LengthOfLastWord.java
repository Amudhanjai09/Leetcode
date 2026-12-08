// Last updated: 8/12/2026, 3:17:38 pm
class Solution {
    public int lengthOfLastWord(String s) {
        String str[]=s.split(" ");
        return str[str.length-1].length();
    }
}