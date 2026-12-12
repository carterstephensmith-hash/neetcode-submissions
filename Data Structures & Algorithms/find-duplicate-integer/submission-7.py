class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = 0
        fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        print(slow)
        slow2 = 0
        while slow != slow2:
            slow = nums[slow]      # 1 step
            slow2 = nums[slow2]     # 1 step
        return slow