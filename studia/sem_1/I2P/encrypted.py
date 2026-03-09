'''In this task you have to write a program that will convert binary representation into characters using ASCII table.

   Sample input:
   00110000 00110001 00110001 00110000 00110001 00110001 00110001 00110000 00100000 00110000 00110001 00110001 00110001 00110000 00110001 00110000 00110000
   
   Sample output:
   01101110 01110100
   
   Input format:
   One line with space separated binary numbers of lenght 8.
   
   Constrains:
   The length of input line will not exceed 1000
   
   Output Format:
   One line with converted text.'''

strings = input().split()
symbols = []
for string in strings:
    chars = [_ for _ in string]
    chars.reverse()
    num = 0
    for i, char in enumerate(chars):
        num += int(char) * 2**i
    symbol = chr(num)
    symbols.append(symbol)
msg = ''.join(symbols)
print(msg)