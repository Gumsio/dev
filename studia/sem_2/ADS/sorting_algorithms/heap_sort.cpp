// C implementation of heap sort

#include <stdio.h>

// sorts array of n elements using heap sort
void heap_sort(int* array, int nelements);

// sifts down idx element of an array of n elements
void sift_down(int* array, int idx, int nelements);

// swaps idx element with jdx element of an array
void swap(int* array, int idx, int jdx);

// prints elements of an array of n elements
void print_arr(int* array, int nelements);

int main(){
    const int n = 8;
    int arr[n] = {8, 2, 0, -4, 10, -3, 5, -2};
    print_arr(arr, n);
    heap_sort(arr, n);
    print_arr(arr, n);
    return 0;
}

void heap_sort(int* a, int n){
    // initial heapifing
    for (int k=n-1; k>=0; k--)
        sift_down(a, k, n);

    // sorting
    for (int k=n-1; k>0; k--){
        swap(a, 0, k);
        sift_down(a, 0, k);
    }
}

void sift_down(int* a, int i, int n){
    int lchild = 2*i + 1;
    int rchild = 2*i + 2;

    // one child
    if (lchild == n-1){
        if (a[lchild] > a[i]){
            swap(a, i, lchild);
            sift_down(a, lchild, n);
        }
    }

    // two children
    else if (lchild < n-1){
        if (a[rchild] >= a[lchild] && a[rchild] > a[i]){
            swap(a, i, rchild);
            sift_down(a, rchild, n);
        }
        else if (a[rchild] < a[lchild] && a[lchild] > a[i]){
            swap(a, i, lchild);
            sift_down(a, lchild, n);
        }
    }
}

void swap(int* a, int i, int j){
    int tmp = a[i];
    a[i] = a[j];
    a[j] = tmp;
}

void print_arr(int* a, int n){
    for (int k=0; k<n; k++)
        printf("%d, ", a[k]);
    printf("\n");
}

