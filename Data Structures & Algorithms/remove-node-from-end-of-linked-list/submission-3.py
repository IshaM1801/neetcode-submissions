# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        jump=n
        first=head
        
        while jump>0:
            first=first.next
            jump=jump-1
  
        dummy=ListNode(0)
        dummy.next=head
        if first==None:
            head=head.next
        while first!=None:
            dummy=dummy.next
            first=first.next
        dummy.next=dummy.next.next
        return head

        

        

        