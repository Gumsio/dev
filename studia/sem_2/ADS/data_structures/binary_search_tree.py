class Node:
    def __init__(self, value = None):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self, data = None):
        self.root = Node(data)
    
    # insert given number as a leaf
    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            current = self.root
            while True:
                if current.value > data:
                    if current.left is None:
                        current.left = Node(data)
                        break
                    else:
                        current = current.left
                elif current.value < data:
                    if current.right is None:
                        current.right = Node(data)
                        break
                    else:
                        current = current.right
                else:
                    print(f"There is already node with value {data}")
                    break

    # search for given value; return True or False
    def search(self, data):
        if self.root is None:
            return False, None
        else:
            current = self.root
            while True:
                if current.value > data:
                    if current.left is None:
                        return False, None
                    else:
                        current = current.left
                elif current.value < data:
                    if current.right is None:
                        return False, None
                    else:
                        current = current.right
                else:
                    return True, current
    
    # return all children nodes of node start; for delete function purpose
    def get_children(self, start):
        queue = []
        children = []
        if start.left:
            queue.append(start.left)
        if start.right:
            queue.append(start.right)
        while queue != []:
            curr = queue.pop(0)
            children.append(curr.value)
            if curr.right:
                queue.append(curr.right)
            if curr.left:
                queue.append(curr.left)
        return children

    # delete node with given value if exists; rebuild whole tree to be valid
    def delete(self, data):
        data_exists, del_node = self.search(data)
        if data_exists:
            children_values = self.get_children(del_node)
            curr = self.root
            if curr.value == data:
                self.root = None
            else:
                while True:
                    if curr.value > data:
                        if curr.left.value == data:
                            curr.left = None
                            break
                        curr = curr.left
                    else:
                        if curr.right.value == data:
                            curr.right = None
                            break
                        curr = curr.right
                for child_val in children_values:
                    self.insert(child_val)
            
    # print tree with specified type of traversal
    def print_tree(self, traversal_type):
        if traversal_type == "preorder":
            print("Pre-order traversal:\t| " + self.preorder_print(self.root, ""))
        elif traversal_type == "inorder":
            print("In-order traversal:\t| " + self.inorder_print(self.root, ""))
        elif traversal_type == "levelorder":
            print("Level-order traversal:\t| " + self.levelorder_print(self.root, ""))
        else:
            print("Program only prints tree traversals pre-order, in-order and level-order")

    # pre-order traversal
    def preorder_print(self, start, traversal):
        if start:
            traversal += (str(start.value) + ' | ')
            traversal = self.preorder_print(start.left, traversal)
            traversal = self.preorder_print(start.right, traversal)
        return traversal
    
    # in-order traversal
    def inorder_print(self, start, traversal):
        if start:
            traversal = self.inorder_print(start.left, traversal)
            traversal += (str(start.value) + ' | ')
            traversal = self.inorder_print(start.right, traversal)
        return traversal
    
    # level-order traversal
    def levelorder_print(self, start, traversal):
        queue = []
        if start is None:
            return traversal
        else:
            queue.append(start)
        while queue != []:
            current = queue.pop(0)
            if current.left is not None:
                queue.append(current.left)
            if current.right is not None:
                queue.append(current.right)
            traversal += (str(current.value) + " | ")
        return traversal


        

bst = BinarySearchTree(10)                  #                10
bst.root.left = Node(5)                     #            /        \  
bst.root.left.left = Node(3)                #           5          15
bst.root.left.right = Node(7)               #         /   \      /    \
bst.root.right = Node(15)                   #        3     7    12     17
bst.root.right.left = Node(12)              #       / \   /              \
bst.root.right.right = Node(17)             #     i2  i4 i6              i19    (inserted)

print("\nBefore insertion:")
bst.print_tree("preorder")
bst.print_tree("inorder")
bst.print_tree("levelorder")

bst.insert(2)
bst.insert(6)
bst.insert(4)
bst.insert(19)
print("\nInvalid insertion:")
bst.insert(15)

print("\nAfter insertion:")
bst.print_tree("preorder")
bst.print_tree("inorder")
bst.print_tree("levelorder")

a, _ = bst.search(4)
b, _ = bst.search(17)
c, _ = bst.search(8)

print("\nSearching for values in bst:")
print(f"Is 4 in the bst?: {a}")
print(f"Is 17 in the bst?: {b}")
print(f"Is 8 in the bst?: {c}")

bst.delete(5)

print('\nAfter deleting 5')
bst.print_tree("preorder")
bst.print_tree("inorder")
bst.print_tree("levelorder")
