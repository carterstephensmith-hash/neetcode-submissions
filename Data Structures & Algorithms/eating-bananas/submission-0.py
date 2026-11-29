class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        fast = max(piles)
        slow = 1
        result = fast
        while fast >= slow:
            mid = (slow + fast) // 2
            count = 0
            for p in piles:
                count += (p + mid - 1) // mid
            if count > h:
                slow = mid + 1
            else:
                result = mid
                fast = mid - 1
        return result