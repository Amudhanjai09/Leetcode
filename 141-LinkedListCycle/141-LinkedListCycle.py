# Last updated: 8/12/2026, 3:17:32 pm
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow ,fast= head,head

        if slow == None or slow.next == None:
            return False


        while fast!= None and fast.next!=None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False