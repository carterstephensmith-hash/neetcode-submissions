# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        dummy2 = l1
        dummy3 = l2
        while dummy2 or dummy3:
            curr.next = ListNode()
            curr.next.val = 0
            curr = curr.next
            dummy2 = dummy2.next if dummy2 else None
            dummy3 = dummy3.next if dummy3 else None
        curr = dummy
        dummy2 = l1
        dummy3 = l2
        while dummy2 or dummy3:
            v2 = dummy2.val if dummy2 else 0           # CHANGED: use 0 instead of touching None
            v3 = dummy3.val if dummy3 else 0           # CHANGED

            curr.next.val += v2 + v3                   # CHANGED: add to what's there (might hold a carry)
            if curr.next.val >= 10:                    # CHANGED: check the node, not just the two digits
                curr.next.val -= 10
                if curr.next.next is None:             # NEW: make a node for a final carry
                    curr.next.next = ListNode()
                curr.next.next.val += 1                # CHANGED: += instead of =

            curr = curr.next                           # NEW: move curr forward
            dummy2 = dummy2.next if dummy2 else None   # CHANGED
            dummy3 = dummy3.next if dummy3 else None   # CHANGED
        return dummy.next