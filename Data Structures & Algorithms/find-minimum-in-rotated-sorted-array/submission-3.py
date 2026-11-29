class Solution:
    def findMin(self, nums: List[int]) -> int:
        f = 0
        l = len(nums) - 1
        mid = 0
        while f<l:
            mid = (f+l)//2
            if nums[mid] < nums[l]:
                l = mid
            else:
               f = mid +1
        return nums[f]
 
            


