class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l, r = 1, max(piles)
        lowestRate = max(piles)

        while l <= r:
            hours = 0
            middle = (l + r) // 2

            for p in piles:
                hours += math.ceil(p / middle)
                
            if hours <= h:
                lowestRate = min(lowestRate, middle)
                r = middle - 1
            else:
                l = middle + 1

        return lowestRate
