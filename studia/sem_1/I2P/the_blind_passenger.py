t = int(input())
for test_case in range(t):
    n = int(input())
    if n == 1:
        print('poor conductor')
    else:
        row = (n-2)//5 + 1
        min_s_no = row * 5 - 3
        if row % 2 == 1:
            positions = {0: 'W L', 1: 'A L', 2: 'A R', 3: 'M R', 4: 'W R'}
            pos = positions[(n-2)%5]
        else:
            positions = {4: 'W L', 3: 'A L', 2: 'A R', 1: 'M R', 0: 'W R'}
            pos = positions[(n-2)%5]
        print(str(row) + ' ' + pos)