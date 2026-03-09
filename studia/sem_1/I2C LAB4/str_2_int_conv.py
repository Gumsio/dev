number = '0123456789'
number_int = 0
position = 0
for i in reversed(range(len(number))):
    digit = ord(number[i]) - 48
    number_int += digit * 10**position
    position += 1
number = number_int
print(number)
