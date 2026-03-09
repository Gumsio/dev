// merge sort algorithm using only C
#include <stdio.h>
#include <stdlib.h>

void merge_sort(int* a, int len);
void merge_sort_recursion(int* a, int l, int r); 
void merge_sorted_arrays(int* a, int l, int m, int r);

int main(){
    const int arr_size = 6;
    int arr[arr_size] = {1, 10, 2, 0, -1, 3};

    merge_sort(arr, arr_size);

    for (int i = 0; i < arr_size; i++)
        printf("%d, ", arr[i]); 
    printf("\n");

    return 0;
}

void merge_sort(int* a, int len){
    merge_sort_recursion(a, 0, len - 1);
}

void merge_sort_recursion(int* a, int l, int r){
    if (l < r){
        int m = l + (r - l) / 2;
        
        merge_sort_recursion(a, l, m);
        merge_sort_recursion(a, m+1, r);

        merge_sorted_arrays(a, l, m, r);
    }
}

void merge_sorted_arrays(int* a, int l, int m, int r){
    // length of subarrays
    int left_len = m - l + 1;
    int right_len = r - m;
    
    // subarrays copied into temporary arrays
    int left[left_len];
    for (int i = 0; i < left_len; i++)
        left[i] = a[l + i];
    int right[right_len];
    for (int i = 0; i < right_len; i++)
        right[i] = a[m + 1 + i];

    int lidx = 0;
    int ridx = 0;
    for (int i = l; i <= r; i++){
        if (lidx < left_len && ridx < right_len){
            if (left[lidx] < right[ridx])
                a[i] = left[lidx++];
            else
                a[i] = right[ridx++];
        }
        else if (lidx < left_len)
            a[i] = left[lidx++];
        else
            a[i] = right[ridx++];
    }
}