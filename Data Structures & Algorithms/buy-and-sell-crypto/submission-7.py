class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp =0
        i = 0 
        j = 1
        while j < len(prices):
            profit = prices[j]-prices[i]
            if profit <0 :
                i=j 
                j+=1
            else:
                j+=1
            maxp = max(profit,maxp)    
               

            

        return maxp            
        