sequence = [char for char in input()]
chunk = []
brackets = {'(': ('o', 1),
            ')': ('c', 1),
            '[': ('o', 2),
            ']': ('c', 2),
            '{': ('o', 3),
            '}': ('c', 3),}
corr = True
for i, char in enumerate(sequence):
    var = brackets[char][0]
    bra_type = brackets[char][1]
    if var == 'o':
        chunk.append(char)
    else:
        if not chunk:
            corr = False
            break
        prev = chunk.pop(-1)
        prev_type = brackets[prev][1]
        if bra_type != prev_type:
            corr = False
if chunk: corr = False
print(corr)