def heuristic(state) -> float:
        dist_sum = 0
        for pos, val in enumerate(state[1]):
            y_dist = abs( val//3 - pos//3 )
            x_dist = abs( val%3 - pos%3 )
            dist_sum = dist_sum + y_dist + x_dist
        return dist_sum

state = (4, (7, 2, 4, 5, 0, 6, 8, 3, 1))
print(heuristic(state))