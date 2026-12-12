# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        first=head
        if head==None or head.next==None or head.next.next==None:
            return False
        second=head.next.next
        
        while first!=second:
            first=first.next
            if first.next==None or second==None or second.next==None :
                return False
            second=second.next.next
            
            
        return True


        
        