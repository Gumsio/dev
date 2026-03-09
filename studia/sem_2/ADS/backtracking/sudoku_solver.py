board = [   [5   , 3  , '.', '.', 7  , '.', '.', '.', '.'],
            [6   , '.', '.', 1  , 9  , 5  , '.', '.', '.'],
            ['.' , 9  , 8  , '.', '.', '.', '.', 6  , '.'],
            [8   , '.', '.', '.', 6  , '.', '.', '.', 3  ],
            [4   , '.', '.', 8  , '.', 3  , '.', '.', 1  ],
            [7   , '.', '.', '.', 2  , '.', '.', '.', 6  ],
            ['.' , 6  , '.', '.', '.', '.', 2  , 8  , '.'],
            ['.' , '.', '.', 4  , 1  , 9  , '.', '.', 5  ],
            ['.' , '.', '.', '.', 8  , '.', '.', 7  , 9  ],    ]


# print sudoku in command line
def print_sudoku( board ):
    for i in range(9):
        for j in range(9):
            print( f"{board[i][j]}     ", end="" )
        print("\n")


# check if value at (x,y) coordinates is valid by sudoku rules
def is_valid( board, x, y ):
    curr_val = board[x][y]

    # case when saving value on the board didn't succeed
    if type(curr_val) != int:
        print("fatal program error!: sudoku contains non-numbers!")
        quit()

    else:
        # check numbers in x-th row
        for j in range(9):
            val = board[x][j]
            # this position wasn't filled yet
            if type(val) != int:
                continue
            # we don't want to compare current value to itself
            if j == y:
                continue
            if val == curr_val:
                return 0
            
        # check numbers in y-th column
        for i in range(9):
            val = board[i][y]
            # this position wasn't filled yet
            if type(val) != int:
                continue
            # we don't want to compare current value to itself
            if i == x:
                continue
            if val == curr_val:
                return 0
            
        #check 3x3 box containing (x,y) coordinates
        box_x = 3 * (x // 3)     # starting x position
        box_y = 3 * (y // 3)     # starting y position
        for i in range( box_x, box_x + 3 ):
            for j in range ( box_y, box_y + 3 ):
                # we don't want to compare current value to itself
                if i == x and j == y:
                    continue
                val = board[i][j]
                if val == curr_val:
                    return 0
                
        # all tests passed
        return 1


# modify given board in order to solve it
# if no solution exists, None is returned
def solve_sudoku( board, i, j ):
    # this position is already given
    if type(board[i][j]) == int:
        # sudoku solved
        if i == 8 and j == 8:
            return 1
        
        # more empty positions
        else:
            # next position is in the same row
            if j < 8:
                result = solve_sudoku( board, i, j + 1 )
                if result: return 1

            # next position is in the next row
            else:
                result = solve_sudoku( board, i + 1, 0 )
                if result: return 1

    # this position is empty
    else:
        for num in range(1, 10):
            board[i][j] = num
            if is_valid( board, i, j ):
                # sudoku solved
                if i == 8 and j == 8:
                    return 1
                
                # more empty positions
                else:
                    # next position is in the same row
                    if j < 8:
                        result = solve_sudoku( board, i, j + 1 )
                        if result: return 1
                        # backtracking
                        board[i][j] = '.'

                    # next position is in the next row
                    else:
                        result = solve_sudoku( board, i + 1, 0 )
                        if result: return 1
                        # backtracking
                        board[i][j] = '.'
                    
            else:
                board[i][j] = '.'

    # no valid numbers for this position with current state of the board
    return 0

result = solve_sudoku( board, 0, 0 )
if result:
    print_sudoku( board )
else:
    print("no solution!")