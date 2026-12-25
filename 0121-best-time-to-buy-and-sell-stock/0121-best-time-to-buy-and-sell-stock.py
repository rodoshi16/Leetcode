class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        mp = 0
        for p in prices:
            if p < buy:
                buy = p
            else:
                pro = p - buy
                mp = max(mp, pro)

        return mp
        


            






        
        
    
       
            
            
        
        
        
        
        
        