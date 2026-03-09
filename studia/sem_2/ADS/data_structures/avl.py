class Node:
    def __init__(self, data = None):
        self.value = data
        self.height = 1
        self.left = None
        self.right = None

class AVL:
    def __init__(self, data):
        self.root = Node(data[0])
        for val in data[1:]:
            self.insert(val)

    # assign height to all nodes in tree
    def height_update(self):
        if self.root:
            root = self.root
            root.height = 1 + max(self._height_update(root.left), self._height_update(root.right))

    # recursive function for height_update purpose
    def _height_update(self, start):
        if start:
            start.height = 1 + max(self._height_update(start.left), self._height_update(start.right))
            return start.height
        else:
            return 0

    # right child becomes sub-root
    def left_rotate(self, sub_root):
        new_root = sub_root.right
        sub_root.right = new_root.right
        new_root.right = new_root.left
        new_root.left = sub_root.left
        sub_root.left = new_root
        new_root.value, sub_root.value = sub_root.value, new_root.value

    # left child becomes sub-root
    def right_rotate(self, sub_root):
        new_root = sub_root.left
        sub_root.left = new_root.left
        new_root.left = new_root.right
        new_root.right = sub_root.right
        sub_root.right = new_root
        new_root.value, sub_root.value = sub_root.value, new_root.value

    # rebalance tree after insertion or deletion when needed
    def rebalance(self):
        # make list of imbalanced nodes
        self.height_update()
        _, levelorder_nodes = self.levelorder(self.root)
        imbalanced_nodes = self.find_imbalance(reversed(levelorder_nodes))

        # rotate imbalanced nodes if any
        while imbalanced_nodes != []:
            sub_root = imbalanced_nodes.pop(0)
            lheight = sub_root.left.height if sub_root.left else 0
            rheight = sub_root.right.height if sub_root.right else 0
            if (lheight - rheight) > 1:
                self.right_rotate(sub_root)
            elif (lheight - rheight) < -1:
                self.left_rotate(sub_root)

            # update list of imbalanced nodes after rotation
            self.height_update()
            _, levelorder_nodes = self.levelorder(self.root)
            imbalanced_nodes = self.find_imbalance(reversed(levelorder_nodes))
        
    # return all nodes with imbalance
    def find_imbalance(self, revers_levelorder_traversal):
        imbalanced_nodes = []
        for sub_root in revers_levelorder_traversal:
            lheight = sub_root.left.height if sub_root.left else 0
            rheight = sub_root.right.height if sub_root.right else 0
            if abs(lheight - rheight) > 1:
                imbalanced_nodes.append(sub_root)
        return imbalanced_nodes

    # search for node with value data; return True/False and node with searched value if exists, None otherwise
    def search(self, data):
        if self.root:
            curr = self.root
            while True:
                if curr.value > data:
                    if curr.left:
                        curr = curr.left
                    else:
                        return False, None
                elif curr.value < data:
                    if curr.right:
                        curr = curr.right
                    else:
                        return False, None
                else:
                    return True, curr
        else:
            return False, None

    # insert node with value data
    def insert(self, data):
        if self.root:
            curr = self.root
            while True:
                if curr.value > data:
                    if curr.left:
                        curr = curr.left
                    else:
                        curr.left = Node(data)
                        self.rebalance()
                        break
                elif curr.value < data:
                    if curr.right:
                        curr = curr.right
                    else:
                        curr.right = Node(data)
                        self.rebalance()
                        break
                else: 
                    print(f"Node with value {data} already exists!")
                    break
        else:
            self.root = Node(data)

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
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
        return children

    # delete node with value data if exists; rebalance the tree after
    def delete(self, data):
        data_exists, del_node = self.search(data)
        if data_exists:
            children_values = self.get_children(del_node)
            curr = self.root
            if curr.value == data:
                self.root = None
                for child_val in children_values:
                    self.insert(child_val)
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
            inorder_traversal, _ = self.levelorder(self.root)
            print("Level-order traversal:\t| " + inorder_traversal)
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
    def levelorder(self, start):
        queue = []
        nodes = []
        traversal = ""
        if start is None:
            return traversal, nodes
        else:
            queue.append(start)
        while queue != []:
            current = queue.pop(0)
            if current.left is not None:
                queue.append(current.left)
            if current.right is not None:
                queue.append(current.right)
            traversal += (str(current.value) + " | ")
            nodes.append(current)
        return traversal, nodes

# initializing avl
avl = AVL([10, 5, 3, 7, 15, 12, 17])
                                                    #           10
                                                    #         /    \
# insertion test                                    #        5      15
print("\nBefore inserting:")                        #       / \     / \
avl.print_tree("preorder")                          #      3   7   12  17
avl.print_tree("inorder")
avl.print_tree("levelorder")

avl.insert(2)
avl.insert(6)
avl.insert(4)

# invalid insertion test
print("\nInvalid insertion:")
avl.insert(15)                                      #               10
                                                    #            /      \
print("\nAfter inserting:")                         #           5        15
avl.print_tree("preorder")                          #         /  \      /  \
avl.print_tree("inorder")                           #        3    7    12   17
avl.print_tree("levelorder")                        #       /\   /
                                                    #      2  4 6
# value search test
a, _ = avl.search(5)
b, _ = avl.search(12)
c, _ = avl.search(0)
print(f"\nIs 5 in the tree?: {a}")
print(f"Is 12 in the tree?: {b}")
print(f"Is 0 in the tree?: {c}")

# insertion test, when rebalancing is needed        #       after rebalancing
avl.insert(1)                                       #               5
print("\nAfter inserting and rebalancing:")         #           /       \
avl.print_tree("preorder")                          #          3         10
avl.print_tree("inorder")                           #         / \       /  \
avl.print_tree("levelorder")                        #        2   4     7    15
                                                    #       /         /    /  \
                                                    #      1         6    12   17

# deleting test
avl.delete(3)
print("\nAfter deleting 3:")
avl.print_tree("preorder")
avl.print_tree("inorder")
avl.print_tree("levelorder")