# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def findnumber(self,head:Optional[ListNode]) -> Optional[ListNode]:
        first=head
        num,i=0,0
        while first!=None:
            num+=(first.val)*pow(10,i)          
            i+=1
            first=first.next
        return num
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num1=self.findnumber(l1)
        num2=self.findnumber(l2)
        ans= num1+num2
        dummy=ListNode(0)
        head1=dummy
        while ans>0:
            print(ans,dummy.val)
            dummy.val=ans%10
            next_node=ListNode(0)
            dummy.next=next_node
            

            ans=ans//10
            print(ans,dummy.val)
            if ans==0:
                dummy.next=None
            dummy=dummy.next
        return head1
        


        