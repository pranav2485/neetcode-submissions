class Solution:
    
    """
    brute force with 2 for loops
    time : O(n2)    
    space : O(n)

    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                profit = prices[j] - prices[i]
                max_profit = max(profit, max_profit)

        return max_profit            

    """    
    """ sliding window """
    def maxProfit(self, prices: List[int]) -> int:

        l, r = 0, 1
        max_profit = 0

        while r < len(prices):
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                max_profit = max(profit, max_profit)
              # r += 1  we can remove and add it out 
            else:
                l = r 
              # r += 1   we can remove and add it out 
            r += 1     
        return max_profit

