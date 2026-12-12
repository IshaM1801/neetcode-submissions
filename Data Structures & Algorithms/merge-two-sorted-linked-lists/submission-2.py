# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
            first=list1
            second= list2
            if second==None:
                return list1
            if first==None:
                return list2
            h=ListNode(0)
            ans=h
            while (first!=None and second!=None):
                if first.val>second.val:
                    ans.next= second
                    second=second.next
                    print(ans.val)
                elif second.val>first.val:
                    ans.next=first
                    first=first.next
                    print(ans.val)
                elif first.val==second.val:
                    ans.next=second
                    second=second.next
                    ans.next.next=first
                    first=first.next
                    ans=ans.next
                ans=ans.next
            print(ans.val,second)
            while second!=None:
                ans.next=second
                second=second.next
                ans=ans.next
                
            while first!=None:
                ans.next=first
                
                first=first.next
                ans=ans.next
                
            
            return (h.next)



        