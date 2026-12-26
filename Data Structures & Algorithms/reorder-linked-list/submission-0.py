# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# 0 1 2 3
# x     x 
# 0 3 1 2
#

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast = head
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        first_half = head

        def reverse(slow: ListNode) -> ListNode:
            cur, prev = slow, None
            while cur:
                next = cur.next
                cur.next = prev
                prev, cur = cur, next
            return prev
                
        second_half_reversed = reverse(slow)
        cur = first_half

        while cur.next and second_half_reversed:
            next = cur.next
            cur.next = second_half_reversed
            second_next = second_half_reversed.next
            second_half_reversed.next = next
            cur, second_half_reversed = next, second_next
        
        cur.next = None        

