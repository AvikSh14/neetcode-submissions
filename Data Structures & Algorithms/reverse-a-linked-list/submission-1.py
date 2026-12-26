# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        
        runner = head
        prev = None
        # prev.next = None
        while runner:
            cur_node = runner
            runner = runner.next
            cur_node.next = prev
            prev = cur_node
        return prev
            
        