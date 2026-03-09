# Adjacency list to edge list


# return edge list from adjacency list
def altoel(dic):
    el = []
    for from_node, to_node_list in dic.items():
        for to_node in to_node_list:
            if ( from_node, to_node ) not in el and ( to_node, from_node ) not in el:
                el.append( (from_node, to_node) )
    return el


# key - adjacent from
# list of values - adjacent to
# undirected graph
ad_list = {'A': ['C', 'D'],
           'B': ['G'],
           'C': ['A', 'D', 'H'],
           'D': ['A', 'C', 'E', 'H'],
           'E': ['D'],
           'F': ['G', 'J'],
           'G': ['B', 'F', 'J'],
           'H': ['C', 'D'],
           'I': ['D', 'J'],
           'J': ['F', 'G', 'I']}

# directed graph
dir_ad_list = { 'A': ['D'],
                'B': [],
                'C': ['A'],
                'D': ['C', 'E'],
                'E': [],
                'F': [],
                'G': ['B', 'F'],
                'H': ['C', 'D'],
                'I': ['D', 'J'],
                'J': ['F', 'G']}


edge_list = altoel(ad_list)
dir_edge_list = altoel(dir_ad_list)

print('\n', edge_list)
print('\n', dir_edge_list)
