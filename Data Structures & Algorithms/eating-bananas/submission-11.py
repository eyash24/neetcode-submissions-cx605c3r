from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l , r = 1, max(piles)
        min_rate = r

        while l <= r:            
            mid = int((l+r) / 2)
            hours = 0
            for b in piles:
                hours += (b // mid)  
                if (b % mid > 0):        
                    hours += 1 

            # print(l, r, mid, hours)
            if hours <= h:
                min_rate = min(min_rate, mid)
                r = mid - 1
            else:
                l = mid + 1

        return min_rate
