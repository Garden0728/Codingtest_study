class LinkedList(object):
    def __init__(self):
        self.size = 0
        self.tail = None
        self.head = None

    def append(self,value):
        pass
    def get(self, idx):
        current = self.head
        for _ in range(idx):
            current = current.next
        return current.value
    def insert_at(self, idx, value):
        newNode = Node(value)
        if idx == 0:
            newNode.next = self.head
            self.head = newNode
        else:
            current = self.head
            for _ in range(idx-1):
                current = current.next

            newNode.next = current.next
            current.next = newNode
    def remove(self, idx):
        if idx == 0:
            self.head = self.head.next
        else:
            current = self.head
            for _ in range(idx-1):
                current = current.next
            current.next = current.next.next
    def insert_back(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

class Node :
    def __init__(self, value = 0, next = None) :
        self.value = value
        self.next = next

ll = LinkedList()
ll.insert_back(1)
ll.insert_back(2)
ll.insert_back(3)
ll.insert_back(4)


first = Node(1)
second = Node(2)
third = Node(3)
first.next = second
second.next = third
first.value = 6

ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)
ll.append(5)
ll.remove(3)




