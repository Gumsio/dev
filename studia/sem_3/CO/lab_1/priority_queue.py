import random as r

class Pair:
    def __init__(self, value: int, priority: int):
        self.v = value
        self.p = priority

def enqueue(arr: list, item: Pair):
    arr.append(item)
    heapify(arr)

def dequeue(arr: list) -> Pair:
    item = arr.pop(0)
    heapify(arr)
    return item

def print_pq(arr: list):
    for pair in arr:
        print(pair.v, end=", ")
    print("\n")

def heapify(arr: list):
    n = len(arr)
    for i in range( n-1, -1, -1 ):
        sift_down(arr, i)

def sift_down(arr: list, i: int):
    n = len(arr)
    lchild = 2*i + 1
    rchild = 2*i + 2

    # one child
    if (lchild == n-1):
        if (arr[lchild].p > arr[i].p):
            arr[i], arr[lchild] = arr[lchild], arr[i]
            sift_down(arr, lchild)

    # two children
    if (lchild < n-1):
        if (arr[rchild].p >= arr[lchild].p and arr[rchild].p > arr[i].p):
            arr[i], arr[rchild] = arr[rchild], arr[i]
            sift_down(arr, rchild)

        elif (arr[lchild].p > arr[rchild].p and arr[lchild].p > arr[i].p):
            arr[i], arr[lchild] = arr[lchild], arr[i]
            sift_down(arr, lchild)

pq = []

for i in range(10):
    enqueue(pq, Pair(r.randint(1,20), r.randint(1,20)))

print_pq(pq)

for i in range(10):
    item = dequeue(pq)
    print("(",item.v,", ",item.p,")", end=", ")
print("\n")


