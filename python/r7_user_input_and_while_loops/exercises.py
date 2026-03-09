'''7-8. Deli: Make a list called sandwich_orders and fill it with the names of various
sandwiches. Then make an empty list called finished_sandwiches. Loop through
the list of sandwich orders and print a message for each order, such as I made
your tuna sandwich. As each sandwich is made, move it to the list of finished
sandwiches. After all the sandwiches have been made, print a message listing
each sandwich that was made.'''

'''7-9. No Pastrami: Using the list sandwich_orders from Exercise 7-8, make sure
the sandwich 'pastrami' appears in the list at least three times. Add code
near the beginning of your program to print a message saying the deli has
run out of pastrami, and then use a while loop to remove all occurrences of
'pastrami' from sandwich_orders. Make sure no pastrami sandwiches end up
in finished_sandwiches.'''


sandwich_orders = ['vege', 'cheesy', 'mushroom', 'polish', 'mayo']
finished_sandwiches = []

sandwich_orders = ['pastrami', 'vege', 'cheesy', 'pastrami', 'mushroom', 'polish', 'pastrami', 'mayo']
if 'pastrami' in sandwich_orders:
    print("Sorry we runned out of pastrami :(. We cannot realize your order")
    while 'pastrami' in sandwich_orders:
        sandwich_orders.remove('pastrami')

while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print("We prepared your " + current_sandwich + " sandwich :)")
    finished_sandwiches.append(current_sandwich)
print("We made following sandwiches:")
for sandwich in finished_sandwiches:
    print(sandwich)

