# Q1. what is single linked list ?

# steps :
# 1. node = (data + Reference to the next node)

# node  = (data + Reference of next node i.e. it point to the next element of the list)

# whenever linkeklist is initialised it is initialised in this format:
#     node = (data + None)
#     Li = (data1 -> (data2 -> (data3 -> None)))

# Next Data is always in previous data reference this way linked list works:
# start/head =10 -> None
# 10 ->(20 -> 30 -> None)

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
        
class Linked_List:
    def __init__(self):
        self.head = None        

    def insert(self, data):
        new_node = Node(data)
        # 30 -> None
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        
        while last.next: 
        #Checks emptiness retuen false if empty and return true for non empty
            last = last.next
        last.next = new_node
        
    def print(self):
      info = self.head
      # print(self.head.data)
      print(f"peak value : {info.data}")
      while info:
        print(f"{info.data} ->", end = " ")
        info = info.next
      print("None")  
    
    def insert_at_start(self, data):
      #   10 -> 20 -> 30 -> None  
      #   40 -> 10 -> 20 -> 30 -> None
      new_node = Node(data)
      new_node.next = self.head
      self.head = new_node

    def delete(self, data):
      if self.head is None: #LL u=is emopty
        print("Deletionn Error: The linked List is empty")
        return
      
      if self.head.data == data: #data is head value delete it and point to next
        self.head = self.head.next
        return
      10 - 20 - 10 - 20
      current = self.head
      while current:
        if current.data == data:
          break
        previous = current
        current = current.next
        
      # If data not found in list
      if current is None:
        print("Deletion Error: Data not found in the linked list")
      else:
        previous.next = current.next
    
    def insertByIndex(self, index, element):
        newNode = Node(element) data -> 400  200 -> None
        if index == 0: 
            newNode.next = self.head
            self.head = newNode
            return
        temp = self.head  #100 -> 200 -> 300  
        current_index = 0  #1 
        while temp and current_index < index - 1:
            temp = temp.next  
            current_index += 1
        if temp:
            newNode.next = temp.next
            temp.next = newNode
        else:
            print(f"{index} Not found")
       
if __name__=='__main__':          
  obj = Linked_List()   
  # print('')   
  obj.insert(100)
  obj.insert(200)
  obj.insert(300)
  obj.insertByIndex(2, 400)
  obj.print()


print(obj.head)