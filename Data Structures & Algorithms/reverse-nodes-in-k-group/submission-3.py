# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse_linked_list(
    self,
    head: Optional[ListNode],
    prev: Optional[ListNode],
    k: int,
) -> tuple[Optional[ListNode], Optional[ListNode], Optional[ListNode]]:
       
        i=0
        curr=head
        prev=prev
        while curr and i<k:
            
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node
            i+=1
         
        return next_node,prev,head

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        first=head
        i=1
        start=first
        ans=start
        dummy=ListNode(0)
        dummy.next=head
        prev=dummy
        while first!=None:
            first=first.next
            if first==None:
                prev.next=start
                break
            i+=1
            if i==k:
                
                
                start,prev.next,prev=self.reverse_linked_list(start,prev,k)
                if start==None:
                    prev.next=None
                    break
                first=start
                i=1
        return dummy.next

            
                



        