n = int(input())
board = [[int(x) for x in input().split()] for _ in range(n)]
pos_moves = {'d': (0, 1),
             'r': (1, 0),}
