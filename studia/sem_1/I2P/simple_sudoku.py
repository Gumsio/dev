def prod(list):
    result = 1
    for element in list:
        result = result * element
    return result

matrix = [[int(x) for x in input().split()] for loop_count in range(9)]
is_sudoku = True
is_x = True

for row in matrix:
    if sum(row) != 45 or prod(row) != 362880:
        is_sudoku = False
        break

if is_sudoku:
    for i in range(9):
        sum_of_digits = 0
        for row in matrix:
            sum_of_digits += row[i]
        if sum_of_digits != 45:
            is_sudoku = False
            break

if is_sudoku:
    sum_on_diagonal = 0
    for i in range(9):
        sum_on_diagonal += matrix[i][i]
    if sum_on_diagonal != 45:
        is_x = False
    
    sum_on_diagonal = 0
    j = 8
    for i in range(9):
        sum_on_diagonal += matrix[i][j]
        j -= 1
    if sum_on_diagonal != 45:
        is_x = False

if is_x and is_sudoku:
    print('X')
elif is_sudoku:
    print(True)
else:
    print(False)
    
