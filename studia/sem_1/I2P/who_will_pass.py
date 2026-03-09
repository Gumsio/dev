def get_neighbourhood(matrix, row, column):
    neighbourhood = []
    dimension = len(matrix)
    directions = [(-1,-1), (0,-1), (1,-1), (-1,0), (1,0), (-1,1), (0,1), (1,1)]
    for x, y in directions:
        new_row, new_column = row + x, column + y
        if new_row in range(dimension) and new_column in range(dimension):
            neighbourhood.append(matrix[new_row][new_column])
    return neighbourhood


n = int(input())
matrix = [[int(x) for x in input().split()] for loop_count in range(n)]
pass_matrix = []

for i in range(n):
    vector = []
    for j in range(n):
        score = matrix[i][j]
        if score >= 3:
            vector.append(1)
        else:
            neighbours = get_neighbourhood(matrix, i, j)
            average = sum(neighbours) / len(neighbours)
            if average >= 3:
                vector.append(1)
            else:
                vector.append(0)
    pass_matrix.append(vector)


for row in pass_matrix:
    string = ' '.join([str(x) for x in row])
    print(string)


