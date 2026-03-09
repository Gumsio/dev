n = int(input())
map_ = [[int(x) for x in list(input())] for i in range(n)]
already_checked = []
neighbours = []
island_count = 0


def checking_neighbours(element):
    '''if condition met, adds elements that are adjacent to given element to a list of neighbours'''
    a, b = element[1], element[2]
    if a != 0:
        up = (map_[a-1][b], a-1, b)
        if up not in already_checked and up not in neighbours:
            neighbours.append(up)
    if a != n-1:
        down = (map_[a+1][b], a+1, b)
        if down not in already_checked and down not in neighbours:
            neighbours.append(down)
    if b != 0:
        left = (map_[a][b-1], a, b-1)
        if left not in already_checked and left not in neighbours:
            neighbours.append(left)
    if b != n-1:
        right = (map_[a][b+1], a, b+1)
        if right not in already_checked and right not in neighbours:
            neighbours.append(right)



for i in range(n):
    for j in range(n):
        current_element = (map_[i][j], i, j)     #current_element = (value - 0/1, row, collumn)
        if current_element in already_checked:
            continue
        if current_element[0] == 1:
            already_checked.append(current_element)
            checking_neighbours(current_element)

            while neighbours:
                current_element = neighbours.pop()
                if current_element[0] == 1:
                    already_checked.append(current_element)
                    checking_neighbours(current_element)
            island_count += 1
            
print(island_count)
