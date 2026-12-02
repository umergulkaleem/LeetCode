# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        # count = 0
        # curr =head
        # while curr:
        #     curr = curr.next
        #     count+=1
        # count -=k

        # p1 = head
        # tmp =1 
        # while tmp<k:
        #     p1 = p1.next
        #     tmp+=1
            
        # p2 = head
        # tmp =0 
        # while tmp<count:
        #     p2 = p2.next
        #     tmp+=1
        
        # p1.val,p2.val  = p2.val,p1.val
        # return head

        curr = head
        for i in range(k-1):
            curr = curr.next

        left = curr

        right = head
        while curr.next:
            curr = curr.next
            right = right.next

        right.val,left.val = left.val,right.val
        return head

        