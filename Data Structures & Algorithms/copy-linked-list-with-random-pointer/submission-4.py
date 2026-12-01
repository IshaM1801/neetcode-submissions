"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        first=head
        if head==None:
            dummy=None
            return dummy
        copy={}
        dummy=Node(0)
        
        head1=dummy
        while first!=None:
            dummy.val=first.val
            copy[first]=dummy
            next_node=Node(0)
            dummy.next=next_node
            
            first=first.next
            if first==None:
                dummy.next=None
            dummy=dummy.next
        
        first=head
        
        while first!=None:
            random_key=first.random
            pairing_key=copy[first]
            if random_key!=None:
                pairing_key.random=copy[random_key]
            first=first.next
        return head1