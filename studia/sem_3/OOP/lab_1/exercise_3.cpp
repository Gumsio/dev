#include <iostream>
#include <vector>

void shift(int* arr, int size, int n)
{
    // shifting to the right
    if (n >= 0){
        n = n % size;
        int tmp_arr[n];
        // coping last n elements
        for (int i=0; i<n; i++){
            tmp_arr[i] = arr[size - n + i];
        }
        // shifting
        for (int i=size-n-1; i>=0; i--){
            arr[i+n] = arr[i];
        }
        // putting back copied elements
        for (int i=0; i<n; i++){
            arr[i] = tmp_arr[i];
        }
    }
    // shifting to the left
    else{
        n = -n % size;
        int tmp_arr[n];
        // coping first n elements
        for (int i=0; i<n; i++){
            tmp_arr[i] = arr[i];
        }
        // shifting
        for (int i=n; i<size; i++){
            arr[i-n] = arr[i];
        }
        // putting back copied elements
        for (int i=0; i<n; i++){
            arr[size-n+i] = tmp_arr[i];
        }
    }
}

int main()
{
    int size, n;
    std::cin >> size >> n;
    int* arr = new int[size];
    for (int i = 0; i < size; ++i)
    {
        std::cin >> arr[i];
    }
    
    shift(arr, size, n);
    
    for (int i = 0; i < size; ++i)
    {
        std::cout << arr[i] << std::endl;
    }
    
    delete [] arr;
    return 0;
}