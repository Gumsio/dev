string = 'TeSt 1234 ABC xyz'
string_list = []
for i in range(len(string)):
    char = ord(string[i])
    if char < 65 or char > 96:
        string_list.append(chr(char))
    else:
        string_list.append(chr(char + 32))
string = ''.join(string_list)
print(string)
