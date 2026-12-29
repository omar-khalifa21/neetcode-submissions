# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head
        faster = head
        while fast and faster:
            if fast.next == None:
                return False
            fast = fast.next
            if faster.next == None:
                return False
           
            faster = faster.next.next
            if fast == faster:
                return True
        return False        
        