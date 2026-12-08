// Last updated: 8/12/2026, 3:16:58 pm
class Solution {
    public String reverseWords(String s) {
        String words[]=s.split(" ");
        StringBuffer reverse=new StringBuffer();
      
        for(String word:words){
            StringBuffer reverseword=new StringBuffer(word);
            reverse.append(reverseword.reverse());
            reverse.append(" ");}
            return reverse.toString().trim();
     }
}