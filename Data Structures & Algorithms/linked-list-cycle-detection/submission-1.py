# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        inside = []
        while curr:
            inside.append(curr)
            curr = curr.next
            if curr in inside:
                return True
        return False
