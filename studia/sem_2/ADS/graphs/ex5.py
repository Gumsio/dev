# Using code from ex4

# Adjacency matrix representation
class AdMatrix:

    # initialize adjacency matrix of size n x n, filled with 0's;
    # if directed argument passed, matrix is for digraph
    def __init__(self, n, directed = False):
        self.size = n
        self.digraph = directed
        # n x n matrix filled with 0's
        self.matrix = [ [ 0 for _ in range(n) ] for _ in range(n) ]

    # print whole matrix human readable
    def print_matrix(self):
        print("\nAdjacency Matrix:")
        for row in self.matrix:
            row_str = ""
            for val in row:
                row_str += str(val) + '\t'
            print(row_str)
        print('\n')

    def depth_first(self, start_point):
        traversals = []
        traversal = []
        stack = [ start_point ]
        visited = {}
        # check if all nodes were visited
        while len( visited ) < self.size:
            # true only when graph is not connected and it's needed to traverse another subgraph
            if stack == []:
                traversals.append( traversal )
                traversal = []
                for i in range(self.size):
                    if i not in visited:
                        stack.append(i)
                        break
            else:
                curr = stack.pop()
                if curr in visited: continue
                # adding unvisited neighbours
                for neighbour in self.get_neighbours( curr ):
                    if neighbour not in visited: stack.append( neighbour )
                traversal.append( curr )
                visited[ curr ] = 0
        traversals.append( traversal )
        return traversals
    
    def breadth_first(self, start_point):
        traversals = []
        traversal = []
        queue = [ start_point ]
        visited = {}
        # checks if all nodes were visited
        while len( visited ) < self.size:
            # true only when graph is not connected and it's needed to traverse another subgraph
            if queue == []:
                traversals.append( traversal )
                traversal = []
                for i in range(self.size):
                    if i not in visited:
                        queue.append(i)
                        break
            else:
                curr = queue.pop(0)
                if curr in visited: continue
                # adding unvisited neighbours
                for neighbour in self.get_neighbours( curr ):
                    if neighbour not in visited and neighbour not in queue: queue.append( neighbour )
                traversal.append(curr)
                visited[ curr ] = 0
        traversals.append( traversal )
        return traversals


    # return ids of neighbours to a given node
    def get_neighbours(self, node):
        neighbours = []
        row = self.matrix[node]
        for i, val in enumerate(row):
            if val != 0:
                neighbours.append(i)
        return neighbours
    

# return True if there is a path between point a and b, Flase otherwise
def is_path( adjcacency_m, a, b ):
    trav_list = adjcacency_m.depth_first(0)
    for trav in trav_list:
        if a in trav and b in trav: return True
    return False
        

adm = AdMatrix(10)
# not connected graph
adm.matrix = [ [0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
               [1, 0, 0, 1, 0, 0, 0, 1, 0, 0],
               [1, 0, 1, 0, 1, 0, 0, 1, 0, 0],
               [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
               [0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
               [0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
               [0, 0, 0, 0, 0, 1, 1, 0, 1, 0] ]

# depth first
print("\nDepth first:\n", adm.depth_first(0))

# breadth first
print("Breadth first\n", adm.breadth_first(0))

print(f"\nIs there a path between points 3 and 4?: { is_path(adm, 3, 4) }")
print(f"Is there a path between points 8 and 6?: { is_path(adm, 8, 6) }")
print(f"Is there a path between points 2 and 5?: { is_path(adm, 2, 5) }\n")