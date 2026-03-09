map = { 2: ["a", "b", "c"], 3: ["d", "e", "f"], 4: ["g", "h", "i"],
        5: ["j", "k", "l"], 6: ["m", "n", "o"], 7: ["p", "q", "r", "s"],
        8: ["t", "u", "v"], 9: ["w", "x", "y", "z"] }

inp_nums = [ int(num) for num in input("Input a arrangament of digits from 2 to 9: ") ]
inp_nums.sort()
n = len(inp_nums)

# only arrays in non-descending alphabetical order are valid
def is_valid( arr ):
    for i in range( len(arr) - 1 ):
        if arr[i+1] < arr[i]:
            return 0
    return 1


# find all solutions
def get_solutions( nums ):
    sol_arr = []
    curr_arr = []
    get_solutions_( nums, curr_arr, sol_arr, 0 )
    return sol_arr


# recursive function fo get_solutions
def get_solutions_( nums, curr_arr, sol_arr, idx ):
    # number at given position=idx is mapped to a letter
    for a in map[ nums[idx] ]:
        curr_arr.append(a)
        # valid combination
        if is_valid(curr_arr):
            # valid length
            if idx == n-1:
                sol_arr.append( ''.join(curr_arr) )
                curr_arr.pop(-1)
            # not enough letters
            else:
                get_solutions_( nums, curr_arr, sol_arr, idx + 1 )
                # backtracking
                curr_arr.pop(-1)
        # invalid combination
        else:
            curr_arr.pop(-1)


print( get_solutions(inp_nums) )
    