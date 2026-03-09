string = [char.lower() for char in input()]
is_possible = False
for i, letter_1 in enumerate(string):
    for j, letter_2 in enumerate(string):
        if j <= i:
            continue
        substring_1 = string[ : i]
        substring_2 = string[i+1 : j]
        substring_3 = string[j+1 : ]
        string_copy = substring_1 + substring_2 + substring_3
        r_string = []
        for x in reversed(string_copy):
            r_string.append(x)
        if string_copy == r_string:
            is_possible = True
if is_possible:
    print('YES')
else:
    print('NO')

