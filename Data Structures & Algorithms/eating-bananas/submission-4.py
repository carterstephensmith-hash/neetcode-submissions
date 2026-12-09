class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        
        current = high

        while low <= high:
            mid = (low + high) //2
            #print(low)
            hours = 0
            for p in piles:
                hours+= (p+mid-1) //mid
                
            if hours <= h and mid < current:
                high = mid - 1
                current = mid
            else:
                low = mid + 1
        return current
            