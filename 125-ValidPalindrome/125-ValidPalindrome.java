// Last updated: 8/12/2026, 3:17:42 pm
class Solution {
    public boolean isPalindrome(String s) {
        StringBuffer sb=new StringBuffer(s);
		for(int i=0;i<sb.length();)
			if(!Character.isAlphabetic(sb.charAt(i))&&!Character.isDigit(sb.charAt(i)))
				sb.deleteCharAt(i);
			else
				i++;
		s=sb.toString();
		sb.reverse();
        if(sb.toString().equalsIgnoreCase(s))
        return true;
        else
        return false;
    }
}