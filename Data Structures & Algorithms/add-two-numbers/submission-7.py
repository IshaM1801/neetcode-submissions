# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode(0)
        head=dummy
        first=l1
        second=l2
        carry=0
        while (first!=None or second!=None):
            if second==None and first!=None:
                dummy.val=first.val+carry
                first=first.next
                
                
            elif second!=None and first!=None:
                dummy.val=first.val+second.val+carry
                second=second.next
                first=first.next
                print(dummy.val,carry)
            elif second!=None and first==None:
                dummy.val=second.val+carry
                second=second.next
            
            carry=0
            
            if dummy.val>9:
                carry=1
                dummy.val=dummy.val%10
            if first==None and second==None:
                continue
            else:
                dummy.next=ListNode(0)
                dummy=dummy.next
        if carry==1:
            dummy.next=ListNode(0)
            dummy=dummy.next
            dummy.val=1

        
        return head

        
        