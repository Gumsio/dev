n = input()
chars = [x for x in n]
substrings = []
for i in range(len(chars)):
    for j in range(i, len(chars)):
        if chars[i] == '0': continue
        current_chars = chars[i:j+1]
        while current_chars[-1] == '0':
            del current_chars[-1]
        substrings.append(current_chars)

pal_counter = 0
for substring in substrings:
    if substring == substring[::-1]: pal_counter += 1

print(pal_counter)