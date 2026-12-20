# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        check = set()
        curr = head
        while curr:
            if curr in check:
                return curr
            check.add(curr)
            curr = curr.next
            # print(check)
        return None



        