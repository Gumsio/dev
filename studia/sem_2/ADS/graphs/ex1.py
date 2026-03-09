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


# undirected graph
m_undirected = AdMatrix(4)
m_undirected.add_edge(3, 2)
m_undirected.add_edge(0, 1)
print("\nUNDIRECTED GRAPH\n")
m_undirected.print_matrix()

# directed graph
m_directed = AdMatrix(4, directed = True)
m_directed.add_edge(3, 2)
m_directed.add_edge(0, 1)
print("\nDIGRAPH\n")
m_directed.print_matrix()
