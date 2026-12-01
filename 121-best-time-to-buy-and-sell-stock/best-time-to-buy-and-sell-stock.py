class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mini=prices[0]
        ans=0
        for i in range(1,len(prices)):
            ans=max(ans,prices[i]-mini)
            mini=min(mini,prices[i])
        return ans