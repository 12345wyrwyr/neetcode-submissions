# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        buffer = set()
        while head is not None:
            if head.next not in buffer:
                buffer.add(head.next)
            else:
                return True
            head = head.next
        return False