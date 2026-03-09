statements_num = int(input("How many logical statements you want to consider?: "))    #how many logical statements there are
value_num = 2**statements_num    #how many logical values each statement will have

statements = [[] for i in range(statements_num)]   #it's a list containg all logical statements in number previously inputed

for i in range(statements_num):
    stack = value_num / (2**(i+1))    #this defines the size of portions of 0 and 1
    while len(statements[i]) < value_num:
        for n in range(int(stack)):
            statements[i].append(1)
        for n in range(int(stack)):
            statements[i].append(0)


#TEST
header = " | "
for i in range(statements_num):
    header = header + "S" + str(i) + " | "
print(header)

for i in range(value_num):
    message = " |  "
    for statement in statements:
        message = message + str(statement[i]) + " |  "
    print(message)
    

