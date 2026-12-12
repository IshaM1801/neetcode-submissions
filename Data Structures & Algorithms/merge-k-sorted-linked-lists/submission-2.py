# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:  
    def mergetwolists(self,list1:List[Optional[ListNode]],list2:List[Optional[ListNode]]) -> Optional[ListNode]:
        first=list1
        second=list2
        if first==None:
            return second
        if second==None:
            return first
        dummy=ListNode(0)
        tail=dummy
        while first and second:
            if first.val<=second.val:
                tail.next=first
                first=first.next
            elif second.val<first.val:
                tail.next=second
                second=second.next
            tail=tail.next
        tail.next= first or second
        return dummy.next


    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        
        while len(lists)>1:
            merged=[]
            l=len(lists)
            for i in range(0,l,2):
                merge=self.mergetwolists(lists[i],lists[i+1] if i+1<l else None)
                merged.append(merge)
            lists=merged
        return lists[0] if lists else None 

        