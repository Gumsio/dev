n = int(input())
points = []
for loop_count in range(n):
    x, y = input().split()
    point = (int(x), int(y))
    points.append(point)

def area(point_1, point_2, point_3):
    determinant = point_3[0] * (point_2[1] - point_1[1]) + point_1[0] * (point_3[1] - point_2[1]) + point_2[0] * (point_1[1] - point_3[1])
    return 0.5 * abs(determinant)

smallest_area = area(points[0], points[1], points[2])
biggest_area = smallest_area
for i in range(n):
    for j in range(n):
        for k in range(n):
            if k > j and j > i:
                t_area = area(points[i], points[j], points[k])
                if t_area > biggest_area:
                    biggest_area = t_area
                elif t_area < smallest_area:
                    smallest_area = t_area

print(smallest_area, biggest_area)
