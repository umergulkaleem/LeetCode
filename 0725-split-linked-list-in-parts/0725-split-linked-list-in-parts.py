# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def splitListToParts(self, head: ListNode | None, k: int) -> list[ListNode | None]:
        length,curr = 0,head

        while curr :
            curr = curr.next
            length+=1

        sub_length ,remainder = length//k , length%k
        curr = head
        res = []

        for i in range(k):
            res.append(curr)

            for j in  range(sub_length-1+(1 if remainder else 0)):
                if not curr: break
                curr = curr.next
            
            remainder -=(1 if remainder else 0)
            if curr:

                curr.next,curr = None,curr.next
        return res
        