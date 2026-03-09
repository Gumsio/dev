n = int(input()) % 26
string = list(input())

for i, char in enumerate(string):
    original_value = ord(char)
    if original_value <= 90:
        new_value = original_value + 26 - n
        if new_value > 90:
            new_value = original_value - n
        string[i] = chr(new_value)
    else:
        new_value = original_value + 26 - n
        if new_value > 122:
            new_value = original_value - n
        string[i] = chr(new_value)
    
print(''.join(string))