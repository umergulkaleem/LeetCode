# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:

        curr = head
        dummy = ListNode(0,head)

        prev = dummy

        while curr and curr.next:
            # print(curr.val,"curr")
            # print(curr.next.val,"currnext")
            # print(prev.val,"porev")
            # if curr.val == prev.val:
                
            # while curr.val ==curr.next.val:
            #     prev.next = curr.next.next
            #     # prev = prev.next
            #     curr = prev.next
            # else:
            #     prev = curr
            #     curr = curr.next
            if curr.val ==curr.next.val:
                cnext = curr.next
                while cnext and curr.val ==cnext.val:
                    cnext = cnext.next
                prev.next = cnext
                curr = prev.next
            else:
                prev = curr
                curr = curr.next
            
        return dummy.next
        