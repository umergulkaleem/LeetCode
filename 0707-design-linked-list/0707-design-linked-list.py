class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        

    def get(self, index: int) -> int:
        count = 0
        curr = self.head
        while curr and count<index:
            curr = curr.next
            count+=1
    
        if curr is None:
            return -1

        return curr.val

    def addAtHead(self, val: int) -> None:
        tmp = self.head
        self.head = Node(val)
        self.head.next = tmp
        

    def addAtTail(self, val: int) -> None:
        new = Node(val)
        if self.head is None:
            self.head = new
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index == 0:
            self.addAtHead(val)
            return
        count = 0
        curr = self.head
        while curr and count<index-1:
            curr = curr.next
            count+=1
        if curr is None:
            return
        new = Node(val)
        new.next = curr.next
        curr.next = new
        
    def deleteAtIndex(self, index: int) -> None:
        if self.head is None:
            return
        if index == 0:
            self.head = self.head.next
            return
        count = 0
        curr = self.head
        while curr.next and count < index - 1:
            curr = curr.next
            count += 1

        if curr.next is None:
            return

        curr.next = curr.next.next

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)