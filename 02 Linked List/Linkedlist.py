class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
class LinkedList:
    def __init__(self):
        self.head = None

    def Insert(self, element):
    # Add Element to the end
        newNode = Node(element)
        #If linked list is empty
        if self.head is None:
            self.head = newNode
            return
        # if linkedlist is not empty
        temp = self.head
        while temp.next:
            temp = temp.next
            
        temp.next = newNode
        
    # Insert at the start:
    def InsertAtStart(self, element):
        newNode = Node(element)
        newNode.next = self.head
        self.head = newNode
        
    def display(self):
        # if linkedlist is empty
        if self.head is None:
            print("Linked List is empty")
            return
        # if LL is not empty
        temp = self.head
        while temp:
            print(f"{temp.data} ->", end=" ")
            temp = temp.next
        print("None")
    
    
obj = LinkedList()
obj.Insert(5)
obj.Insert(3)
obj.Insert(7)
obj.display()