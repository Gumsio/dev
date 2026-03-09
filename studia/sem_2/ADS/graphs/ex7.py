# incidence matrix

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

inm = InMatrix(5, [])
inm.matrix = [[1, 0, 0, 0, 1, 1, 0, 0],
       [0, 0, 0, 1, 0, 0, 1, 0],
       [1, 1, 0, 1, 0, 0, 0, 1],
       [0, 1, 1, 0, 1, 0, 1, 0],
       [0, 0, 1, 0, 0, 1, 0, 1]]

def edge_num( incidence_matrix ):
    return len( incidence_matrix.matrix[0] )

print(f"\nThere are {edge_num(inm)} edges in graph:")
inm.print_matrix()