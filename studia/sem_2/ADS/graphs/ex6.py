import time
import random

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

    # add an edge between 2 values
    def add_edge(self, from_idx, to_idx):
        if from_idx == to_idx: return 0

        # when graph is a digraph
        if self.digraph:
            if self.matrix[from_idx][to_idx] == 0:
                self.matrix[from_idx][to_idx] == 1

        # when graph is undirected graph
        else:
            if self.matrix[from_idx][to_idx] == 0:
                self.matrix[from_idx][to_idx] == 1
                self.matrix[to_idx][from_idx] == 1


# Adjacency list

class AdList:
    def __init__(self, n, directed = False):
        self.size = n
        self.digraph = directed
        # initialize n vertecies without connections
        self.list = { k: [] for k in range(n) }

    def add_edge(self, from_idx, to_idx):
        if from_idx == to_idx: return 0
        # same representation for directed and undirected graphs
        # no duplicated adjacencies for undirected graphs
        if to_idx not in self.list[ from_idx ] and from_idx not in self.list[ to_idx ]:
            self.list[ from_idx ].append( to_idx )


# two representation of the same undirected graph

adm = AdMatrix(10)
adm.matrix = [ [0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
               [1, 0, 0, 1, 0, 0, 0, 1, 0, 0],
               [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
               [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
               [0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
               [0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
               [0, 0, 0, 0, 0, 1, 1, 0, 1, 0] ]

adl = AdList(10)
adl.list =  { 0: [3],
              1: [],
              2: [0],
              3: [2, 4],
              4: [],
              5: [],
              6: [1, 5],
              7: [2, 3],
              8: [3, 9],
              9: [5, 6] }

# adjacency list test
start = time.time()
for trial in range(100000):
    tmp = adl
    a, b = random.randint(0, 9), random.randint(0, 9)
    tmp.add_edge(a, b)
end = time.time()
adl_time = end - start

# adjacency matrix test
start = time.time()
for trial in range(100000):
    tmp = adm
    a, b = random.randint(0, 9), random.randint(0, 9)
    tmp.add_edge(a, b)
end = time.time()
adm_time = end - start

print(f"\nAdjacency matrix time: {adm_time}\nAdjacency list time: {adl_time}")