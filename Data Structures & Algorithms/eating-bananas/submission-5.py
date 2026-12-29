import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_calc(piles, k):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/k)
            return hours
        # determine a minimum and maximum rate for k and use that with binary search that satisfies the condition. 
        max_k = max(piles)
        min_k = 1
        ans = 0
        

        while(min_k <= max_k):
            mid_k = min_k + (max_k - min_k) // 2

            if hours_calc(piles, mid_k) <= h:
                ans = mid_k
                max_k = mid_k - 1
            else: 
                min_k = mid_k + 1
        
        return ans

            