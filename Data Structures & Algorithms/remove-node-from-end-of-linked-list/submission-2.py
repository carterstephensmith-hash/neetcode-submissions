# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        first = second = head
        count = 0
        while first:
            count +=1
            first = first.next
        rmv = count - n
        count = 0
        dummy = ListNode(0,head)
        prev = dummy
        for i in range(rmv):
            prev = prev.next
        prev.next = prev.next.next

        return dummy.next