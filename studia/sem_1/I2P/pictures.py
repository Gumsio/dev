h, w, y, x = [int(k) for k in input().split()]
wall = [[int(k) for k in input().split()] for row_count in range(h)]
blank_space = [[0 for k in range(x)] for l in range(y)]

is_possible = False
for a_0 in range(h):
    for b_0 in range(w):
        a = a_0 + y
        b = b_0 + x
        if is_possible or a > h or b > w: break
        sub_wall = []
        for row in wall[a_0 : a]:
            sub_wall.append(row[b_0 : b])
        if sub_wall == blank_space: is_possible = True

print(is_possible)