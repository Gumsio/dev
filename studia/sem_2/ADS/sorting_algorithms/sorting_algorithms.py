# the array to be sorted
original_arr = [12, 2, 4, 0, 57, 3, -14, -2, 8, -156]
arr = original_arr[:] # for demonstration purpose


# swap i-th and j-th value of list a
def swap(a, i, j):
    print(f"swapping {a[i]} with {a[j]}")
    a[i], a[j] = a[j], a[i]
    print(f"list after the swap: {a}\n")


# merge 2 sorted lists (l, r) into 1 sorted list (a) for merge sort
# merge(main list, left sublist, right sublist)
def merge(a, l, r):     
    a_idx, l_idx, r_idx = (0, 0, 0)
    print(f"\nNow we merge {l} and {r}")

    while l_idx < len(l) and r_idx < len(r):
        if l[l_idx] < r[r_idx]:
            a[a_idx] = l[l_idx]
            print(f'Adding {a[a_idx]} to the sorted list -> {a}')
            l_idx += 1
            a_idx += 1
        else:
            a[a_idx] = r[r_idx]
            print(f'Adding {a[a_idx]} to the sorted list -> {a}')
            r_idx += 1
            a_idx += 1

    while l_idx < len(l):
        a[a_idx] = l[l_idx]
        print(f'Adding {a[a_idx]} to the sorted list -> {a}')
        l_idx += 1
        a_idx += 1

    while r_idx < len(r):
        a[a_idx] = r[r_idx]
        print(f'Adding {a[a_idx]} to the sorted list -> {a}')
        r_idx += 1
        a_idx += 1


# spliting list a in half for merge sort
def split_merge(a):
    n = len(a)
    l, r = a[:n//2], a[n//2:]
    print(f"We splited {a} into -> {l} and {r}")
    return l, r


# finds split position for quick sort
def split(a, start, end):
    i = start
    j = end - 1
    pivot = end
    while i < j:
        while i < end and a[i] < a[pivot]:
            print(f'Pushing the i index to the right: {a[i]} -> {a[i+1]}')
            i += 1
        while j > start and a[j] > a[pivot]:
            print(f'Pushing the j index to the left: {a[j]} <- {a[j-1]}')
            j -= 1
        if i < j:
            print(f'\nindex i is smaller than index j')
            swap(a, i, j)
        
    if a[i] > a[pivot]:
        print(f'\nThe pivot is smaller than number at index i')
        swap(a, i, pivot)
    return i


# sift down element of a list for heap sort
def sift_down(a, root_idx, upper):
    while True:
        l_child_idx = 2*root_idx + 1
        r_child_idx = 2*root_idx + 2

        # checks number of children
        if max(l_child_idx, r_child_idx) < upper:                           # 2 children
            print(f'Current parent = {a[root_idx]} has 2 children: left = {a[l_child_idx]} and right = {a[r_child_idx]}')
            if a[root_idx] >= max(a[l_child_idx], a[r_child_idx]): break
            elif a[l_child_idx] > a[r_child_idx]:
                print(f'Swappin parent with left child {a[root_idx]} <-> {a[l_child_idx]}')
                swap(a, root_idx, l_child_idx)
                root_idx = l_child_idx
            else:
                print(f'Swappin parent with right child {a[root_idx]} <-> {a[r_child_idx]}')
                swap(a, root_idx, r_child_idx)
                root_idx = r_child_idx

        elif l_child_idx < upper:                                           # 1 child (left only)
            print(f'Current parent has only 1 child = {a[l_child_idx]}')
            if a[l_child_idx] > a[root_idx]:
                print(f'Swappin parent with its only child {a[root_idx]} <-> {a[l_child_idx]}')
                swap(a, root_idx, l_child_idx)
                root_idx = l_child_idx
            else: break

        else:                                                               # no children
            print(f'Current parent {a[root_idx]} has no children')
            break



# sorting algorithms
# selection sort
def selection_sort(a):
    print('-'*60,'\n\t\tSELECTION SORT\n','-'*60)
    print(f"\nStarting with a list: {a}")
    for i in range(len(a)-1):
        print("New iteration")
        min_id = i
        for j in range(i+1, len(a)):
            if a[j] < a[min_id]:
                min_id = j
        print(f'The smallest value in the not-sorted part of the list: {a[min_id]}')
        swap(a, i, min_id)
    print(f'\nEnding with a list: {a}\n\n')


# insertion sort
def insertion_sort(a):
    print('-'*60,'\n\t\tINSERTION SORT\n','-'*60)
    print(f"\nStarting with a list: {a}")
    for i in range(1, len(a)):
        j = i
        print(f"New iteration, Now we focus on a number: {a[j]}")
        while j > 0 and a[j] < a[j-1]:
            swap(a, j, j-1)
            j -= 1
    print(f'\nEnding with a list: {a}\n\n')


# bubble sort
def bubble_sort(a):
    print('-'*60,'\n\t\tBUBBLE SORT\n','-'*60)
    print(f"\nStarting with a list: {a}")
    sorted = False
    while not sorted:
        print("New iteration")
        sorted = True
        for i in range(1, len(a)):
            if a[i] < a[i-1]:
                swap(a, i, i-1)
                sorted = False
    print(f'\nEnding with a list: {a}\n\n')


# merge sort
def merge_sort(a):
    if len(a) > 1:
        sub_left, sub_right = split_merge(a)

        # recursive part
        merge_sort(sub_left)
        merge_sort(sub_right)

        # merging part
        merge(a, sub_left, sub_right)


# quick sort
def quick_sort(a, start, end):
    if start < end:
        print(f'\nWe work with list {a[start : end + 1]}')
        split_idx = split(a, start, end)
        quick_sort(a, start, split_idx - 1)
        quick_sort(a, split_idx + 1, end)


# heap sort
def heap_sort(a):
    print('-'*60,'\n\t\tHEAP SORT\n','-'*60)
    print(f"\nStarting with a list: {a}")
    for i in range((len(a)-2)//2, -1, -1):
        print(f'\nHeapifying the array')
        print(f'Now {a[i]} is the parent')
        sift_down(a, i, len(a))
    
    for end in range(len(a)-1, 0, -1):
        print(f'Swappin first and last entry in array {a[0]} <-> {a[-1]}')
        swap(a, 0, end)
        print(f'\nNext iteration')
        print(f'Now {a[0]} is the parent')
        sift_down(a, 0, end)
    print(f'\nEnding with a list: {a}\n\n')



selection_sort(arr)
arr = original_arr[:]
insertion_sort(arr)
arr = original_arr[:]
bubble_sort(arr)
arr = original_arr[:]
print('-'*60,'\n\t\tMERGE SORT\n','-'*60)
print(f"\nStarting with a list: {arr}")
merge_sort(arr)
print(f'\nEnding with a list: {arr}\n\n')
arr = original_arr[:]
print('-'*60,'\n\t\tQUICK SORT\n','-'*60)
print(f"\nStarting with a list: {arr}")
quick_sort(arr, 0, len(arr)-1)
print(f'\nEnding with a list: {arr}\n\n')
arr = original_arr[:]
heap_sort(arr)
arr = original_arr[:]