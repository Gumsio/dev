def get_moves(type, coordinates):
    x, y = coordinates
    possible_moves = []
    if type == 'k':
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        for a, b in directions:
            new_x, new_y = x + a, y + b
            if new_x in range(8) and new_y in range(8):
                possible_moves.append((new_x, new_y))
    if type == 'w':
        directions = [(-1,0), (0,-1), (0,1), (1,0)]
        for a, b in directions:
            for k in range(1,8):
                new_x, new_y = x + k*a, y + k*b
                if new_x in range(8) and new_y in range(8):
                    possible_moves.append((new_x, new_y))
    return possible_moves
    

rooks = []
for i in range(8):
    row = [char for char in input()]
    for j, piece in enumerate(row):
        match piece:
            case 'k':
                king = (i, j)
            case 'w':
                rooks.append((i, j))


king_moves = get_moves('k', king)
all_rooks_moves = []
for rook in rooks:
    rook_moves = get_moves('w', rook)
    for move in rook_moves:
        if move not in all_rooks_moves:
            all_rooks_moves.append(move)


under_attack = False
if king in all_rooks_moves:
    under_attack = True

king_can_move = False

for move in king_moves:
    if move not in all_rooks_moves:
        king_can_move = True

if under_attack:
    if king_can_move:
        print('game goes on')
    else:
        print('mat')
else:
    if king_can_move:
        print('game goes on')
    else:
        print('pat')