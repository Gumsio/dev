# Adjacency list representation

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


def max_degree( adjacency_list ):
    max_deg = 0
    for i in range( adjacency_list.size ):
        # when i is adjacent from
        deg = len( adjacency_list.list[i] )
        # when i is adjacent to
        for j in range( adjacency_list.size ):
            if j == i: continue
            arr = adjacency_list.list[j]
            if i in arr: deg += 1
        if deg > max_deg: max_deg = deg
    return max_deg

ad_list = AdList(10)
ad_list.list = {    0: [3],
                    1: [],
                    2: [0],
                    3: [2, 4],
                    4: [],
                    5: [],
                    6: [1, 5],
                    7: [2, 3],
                    8: [3, 9],
                    9: [5, 6]    }

print(f"\nMaximum degree in ad_list is: {max_degree(ad_list)}")