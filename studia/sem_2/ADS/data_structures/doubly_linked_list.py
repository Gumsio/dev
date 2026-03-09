class Node:
    def __init__(self, data):
        self.data = data
        self.idx = None
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self, arr = []):       # if no argument (arr) given, empty list is created
        self.root = None
        for val in arr:
            if self.root is None:
                root_node = Node(val)
                root_node.idx = 0
                self.root = root_node
            else:
                self.append(val)

    # enumerate list; root idx = 0; for prepending, inserting and deleting
    def enum(self):
        current_node = self.root
        i = 0
        while current_node:
            current_node.idx = i
            current_node = current_node.next
            i += 1

    # return value of i-th node in list; assume i-th node exists
    def read(self, i):
        current_node = self.root
        for _ in range(i):
            current_node = current_node.next
        return current_node.data
    
    # overwrite data in i-th node; assume i-th node exists
    def write(self, i, new_data):
        current_node = self.root
        for _ in range(i):
            current_node = current_node.next
        current_node.data = new_data

    # add data at the end of the list
    def append(self, data):
        if self.root is None:           # case when DLL is empty
            root_node = Node(data)      # by appending root node is created
            root_node.idx = 0
            self.root = root_node
        else:                           # case when DLL is not empty
            new_node = Node(data)
            current_node = self.root
            current_idx = 0
            while current_node.next:
                current_node = current_node.next
                current_idx += 1
            current_node.next = new_node
            new_node.prev = current_node
            new_node.idx = current_idx + 1

    # add data at the begining of the list
    def prepend(self, data):
        if self.root is None:           # case when DLL is empty
            root_node = Node(data)      # by prepending root node is created
            root_node.idx = 0
            self.root = root_node
        else:
            new_root = Node(data)
            current_root = self.root
            new_root.next = current_root
            current_root.prev = new_root
            self.root = new_root
            self.enum()

    # insert new node at i-th position
    # previous i-th node and every successive node is shifted 1 position to the right
    # assume i-th node exists already
    def insert(self, i, data):
        current_node = self.root
        current_idx = 0
        for _ in range(i):
            previous_node = current_node
            current_node = current_node.next
            current_idx += 1
        if current_node.idx == 0:       # it's analogous to prepend
            self.prepend(data)
        else:
            new_node = Node(data)
            previous_node.next = new_node
            new_node.prev = previous_node
            new_node.next = current_node
            current_node.prev = new_node
            self.enum()

    # delete i-th node; assume i-th node exists
    # delete one node at a time 
    def delete(self, i):
        current_node = self.root
        for _ in range(i):
            previous_node = current_node
            current_node = current_node.next
        if current_node.prev is None:           # deleting root node
            self.root = current_node.next
            self.enum()
        elif current_node.next is None:         # deleting end node
            previous_node.next = None
        else:                                   # deleting every other node
            next_node = current_node.next
            previous_node.next = next_node
            next_node.prev = previous_node
            self.enum()

    # print whole DLL
    def print(self):
        current_node = self.root
        while current_node:
            print(current_node.data)
            current_node = current_node.next

    # print i-th node; if no argument (i) given, the last node is printed
    def print_current_node(self, i = None):
        if i:
            current_node = self.root
            for _ in range(i):
                current_node = current_node.next
        else:
            current_node = self.root
            while current_node.next:
                current_node = current_node.next
        print(current_node.data)

# example use  of doubly linked list

arr = ['a', 'b', 'c', 'd', 'e']
dll = DoublyLinkedList(arr)
dll.print()                         # printing whole list
print('\n')
dll.prepend('x')                    # adding 'x' at the begining of the list
dll.append('y')                     # adding 'y' at the end of the list
dll.print()
print('\n')
dll.print_current_node()            # printing last node
dll.print_current_node(2)           # prinitng node with idx = 2
value_of_idx4 = dll.read(4)         # retrieving data from node with idx = 4
print(value_of_idx4)
print('\n')
dll.write(3, "new data")            # overwriting content of node with idx = 3 with "new data"
dll.print()
print('\n')
dll.insert(3, "inserted data")      # inserting "inserted data" between nodes with idx = 2 and idx = 3 
dll.print()
print('\n')
dll.delete(5)                       # deleting node with idx = 5
dll.print()