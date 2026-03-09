#include <iostream>

void insertion_sort( int* a, int l );

int main() {
    int arr_size = 6;
    int arr[arr_size] = {1, 5, 20, 4, -2, 3};
    
    insertion_sort(arr, arr_size);

    for (int i = 0; i < arr_size; i++)
        std::cout << arr[i] << ", ";

    return 0;
}

void insertion_sort( int* a, int l ){
    if (l > 1){
        for (int k = 2; k < l; k++){
            int curr = k;
            while( curr > 0 && a[curr - 1] > a[curr] ){
                int tmp = a[curr - 1];
                a[curr - 1] = a[curr];
                a[curr--] = tmp;
            }
        }
    }
}