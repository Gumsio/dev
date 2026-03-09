s1 = [char for char in input()]
s2 = [char for char in input()]
if len(s2) == 1:
    print('TAK') if s2[0] == s1[0] or s2[0] == s1[1] else print('NIE')
else:
    for i, char in enumerate(s1):
        if s1[i] != s2[i]:
            idx = i
            break
    del s1[idx]
    print('TAK') if s1 == s2 else print('NIE')