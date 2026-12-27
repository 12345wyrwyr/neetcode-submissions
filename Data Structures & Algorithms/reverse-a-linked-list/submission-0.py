# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        store = None
        result = None
        i = 0
        while head is not None:
            result = ListNode(head.val, store)
            store = ListNode(head.val, store)
            head = head.next
        return result
