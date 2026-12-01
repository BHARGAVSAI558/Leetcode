class Solution {
    public int mostWordsFound(String[] sentences) {
        int ans=0;

        for(int i=0;i<sentences.length;i++){
            int temp=1;
            String s=sentences[i];
            for(int j=0;j<sentences[i].length();j++){

                if(s.charAt(j)==' '){
                    temp++;
                }
            }
            ans=Math.max(ans,temp);
        }
        return ans;

    }
}