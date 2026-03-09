z = int(input())
for test_count in range(z):
    n = int(input())
    intervals = []
    counter = 0
    for interval_count in range(n):
        a, b = [int(_) for _ in input().split()]
        interval_len = (b-a) + 1
        is_independent = True
        num_repeated = 0
        intervals_copy = intervals[:]
        for a_0, b_0 in intervals_copy:
            if a >= a_0 and b <= b_0:     #interval fully enclosed by already included interval
                is_independent = False
                num_repeated = interval_len
                break
            if a <= a_0 and b >= b_0:     #already included interval enclosed by new bigger one
                num_repeated = (b_0-a_0) + 1
                intervals.remove((a_0, b_0))
                continue
            if a >= a_0 and a <= b_0:     #left part of interval already included
                num_repeated = (b_0-a) + 1
                a = a_0
                intervals.remove((a_0, b_0))
                continue
            if b >= a_0 and b <= b_0:     #right part of interval already included
                num_repeated = (b-a_0) + 1
                b = b_0
                intervals.remove((a_0, b_0))
                continue
            if a-b_0 == 1:
                a = a_0
                intervals.remove((a_0, b_0))
                continue
            if a_0-b == 1:
                b = b_0
                intervals.remove((a_0, b_0))
                continue
        if is_independent:                #interval is not included yet or it is expansion of already inluded smaller one
            intervals.append((a,b))
        counter += interval_len - num_repeated
    print(counter)

            
            
