# sorting array a of n elements
def heap_sort(a, n):
    # initial heapifing
    for i in range(n-1, -1, -1):
        sift_down(a, i, n)

    # sorting
    for i in range(n-1, 0, -1):
        swap(a, i, 0)
        sift_down(a, 0, i)

# sifts down i-th element of array a of n elements
def sift_down(a, i, n):
    lchild = 2*i + 1
    rchild = 2*i + 2

    # one child
    if (lchild == n-1):
        if (a[lchild] > a[i]):
            swap(a, i, lchild)
            sift_down(a, lchild, n)

    # two children
    elif (lchild < n-1):
        if (a[rchild] >= a[lchild] and a[rchild] > a[i]):
            swap(a, i, rchild)
            sift_down(a, rchild, n)

        elif (a[rchild] < a[lchild] and a[lchild] > a[i]):
            swap(a, i, lchild)
            sift_down(a, lchild, n)

# swaps i-th element with j-th element of array a
def swap(a, i, j):
    a[i], a[j] = a[j], a[i]


arr = [1, 0, 2, 10, -2, 3, 5]

print(arr)
heap_sort(arr, len(arr))
print(arr)
