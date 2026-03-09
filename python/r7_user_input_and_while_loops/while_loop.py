message = ""
while message.lower() != "quit":
    message = input("Enter quit to exit: ")
    
prompt = "\nWhat you want to say?\nIf you want to quit type 'exit':\t"
active = True
while active:
    message = input(prompt)
    if message.lower() == 'exit':
        active = False                #<--- this is called a flag
    else:
        print(message)

while True:
    message = input(prompt)
    if message.lower() == 'exit':
        break                         #<--- this automaticaly breaks the loop that it's embedded in
    else:
        print(message)

current_num = 0
while current_num < 10:
    current_num += 1
    if current_num % 2 == 0:
        continue                      #<--- this automaticaly goes to the top of the loop (to condition check) and causes the code after it to not be executed
    print(current_num)
