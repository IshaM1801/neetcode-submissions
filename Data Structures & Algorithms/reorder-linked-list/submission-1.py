# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        first=head
        stack=[]
        while first!=None:
            stack.append(first)
            first=first.next
        slow=head
        fast=head
        while fast!=None and fast.next!=None:
            
            
            slow=slow.next
            fast=fast.next.next
            
            
       
        curr=head
        while curr!=None and curr!=slow :
                    node=stack.pop()
                    next_node=curr.next
                    if next_node==node:
                        curr.next.next=None
                        break
                    
                    curr.next=node
                    node.next=next_node
                     
                    curr=next_node
        if curr==slow:
            curr.next=None
        