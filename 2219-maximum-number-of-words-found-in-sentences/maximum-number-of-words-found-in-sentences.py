class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        ans=0
        for j in range(len(sentences)):

            s=sentences[j]
            temp=1
            for i in range(len(s)):
                w=s[i]
                if w==" ":
                    temp=temp+1
            ans=max(ans,temp)
        return ans
        