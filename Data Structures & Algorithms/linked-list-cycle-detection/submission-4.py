# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        holder = {}

        current = head

        while current is not None:
            if current.next not in holder:
                holder[current.next] = 1
            else:
                return True
        
            current = current.next

        return False