import random as r

class Pair:
    def __init__(self, value, priority):
        self.v: int = value
        self.p: int = priority

class pq:
    def __init__(self):
        self.arr: list[Pair] = []

    def __heapify(self):
        n = len(self.arr)
        for i in range(n-1, -1, -1):
            self.__sift_down(i)

    def __sift_down(self, idx):
        n = len(self.arr)
        lchild: int = 2*idx + 1
        rchild: int = 2*idx + 2

        # only one child
        if (lchild == n-1):
            if (self.arr[lchild].p > self.arr[idx].p):
                self.__swap(lchild, idx)
                self.__sift_down(lchild)

        # two children
        elif (lchild < n-1):
            if (self.arr[rchild].p >= self.arr[lchild].p and self.arr[rchild].p > self.arr[idx].p):
                self.__swap(rchild, idx)
                self.__sift_down(rchild)

            elif (self.arr[lchild].p > self.arr[rchild].p and self.arr[lchild].p > self.arr[idx].p):
                self.__swap(lchild, idx)
                self.__sift_down(lchild)

    def __swap(self, i, j):
        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]

    def enqueue(self, item: Pair):
        self.arr.append(item)
        self.__heapify()

    def dequeue(self):
        item = self.arr.pop(0)
        self.__heapify()
        return item
    
    def print_pq(self):
        for item in self.arr:
            print("(", item.v, ", ", item.p, ")", end=", ")
        print("\n")


my_pq = pq()

for i in range(10):
    my_pq.enqueue(Pair(r.randint(1,20), r.randint(1,20)))

my_pq.print_pq()

for i in range(10):
    item = my_pq.dequeue()
    print("(", item.v, ", ", item.p, ")", end=", ")
print("\n")