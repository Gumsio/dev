n = int(input())
hs = [int(x) for x in input().split()]
max_moves = 0
for k in range(n):
    move_counter = 0
    while True:
        current_h = hs[k]
        k += 1
        if k > n-1: break
        next_h = hs[k]
        if next_h > current_h: break
        move_counter += 1
    if move_counter > max_moves: max_moves = move_counter
print(max_moves)