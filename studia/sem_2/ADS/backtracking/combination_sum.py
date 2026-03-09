inp_nums = [int(num) for num in input("Provide unique integers: ").split()]
inp_target = int(input("Provide the target integer: "))

# makes the inputed array consist of unique elements in case user didn't obey
tmp = []
for num in inp_nums:
    if num not in tmp:
        tmp.append(num)
inp_nums = tmp[:]


# find all solutions
def find_sol( poss_nums, target ):
    sol_arr = []
    curr_arr = []
    find_sol_( curr_arr, sol_arr, poss_nums, target )
    return sol_arr


# recursive function for find_sol
def find_sol_( curr_arr, sol_arr, poss_nums, target ):
    for num in poss_nums:
        curr_arr.append(num)
        # combination is valid
        if is_valid( curr_arr, target ):
            # correct combination found
            if sum(curr_arr) == 7:
                sol_arr.append(curr_arr[:])
                curr_arr.pop(-1)
                # the search is done for predecessor of this position
                # e.g. after 2 2 only 5 gives us sum of 9
                # so there is no sense in checking other numbers after 2 2
                break
            # checking next position
            else:
                find_sol_( curr_arr, sol_arr, poss_nums, target )
                # backtracking
                curr_arr.pop(-1)
        # combination is not valid
        else:
            curr_arr.pop(-1)
            continue




# check if curr_arr pass the conditions
def is_valid( curr_arr, target ):
    # sum must be smaller than target
    if sum(curr_arr) > target:
        return 0
    # elements in array must be in non-descending order
    for i in range( len(curr_arr) - 1 ):
        if curr_arr[i+1] < curr_arr[i]:
            return 0
    return 1


solutions = find_sol( inp_nums, inp_target )
print(solutions)