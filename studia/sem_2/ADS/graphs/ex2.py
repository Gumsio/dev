# Incidence matrix representation from edge list

class InMatrix:

    # n - number of vertecies;
    # edges - list of pairs of vertecies forming an edge
    def __init__(self, n, edges, directed = False):
        self.digraph = directed
        # number of edges
        m = len(edges)
        self.size = (n, m)
        # incidence matrix of size n x m; initialized with 0's
        self.matrix = [ [ 0 for _ in range(m) ] for _ in range(n) ]
        # including edges
        i = 0
        for edge in edges:
            from_idx, to_idx = edge
            if self.digraph:
                self.matrix[from_idx][i] += 1
                self.matrix[to_idx][i] -= 1
                i += 1
            else:    
                self.matrix[from_idx][i] += 1
                self.matrix[to_idx][i] += 1 
                i += 1

    # print whole matrix human readable
    def print_matrix(self):
        print("\nIncidence Matrix:")
        for row in self.matrix:
            row_str = ""
            for val in row:
                row_str += str(val) + '\t'
            print(row_str)
        print('\n')

edges = [(3, 2), (1, 2), (1, 0), (2, 0), (3, 0)]

# directed graph
print("\nDIGRAPH\n")
m_directed = InMatrix(4, edges, directed = True)
m_directed.print_matrix()
''' The graph shows that there are 5 edges between 4 vertecies.
    first column shows that there is an edge from vertex '3' to vertex '2' (3 -> 2).
    Other columns behave the same way.'''


# undirected graph
print("\nUNDIRECTED GRAPH\n")
m_undirected = InMatrix(4, edges, directed = False)
m_undirected.print_matrix()
''' The graph shows that there are 5 edges between 4 vertecies.
    first column shows that there is an edge between vertex '2' and vertex '3' but
    there is no information about the direction of that edge. Other columns behave the same way.'''