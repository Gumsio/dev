#include <iostream>

int linear_search(int* arr, const int length, int val);

int main(){
    const int a_size = 7;
    int a[a_size] = {1, 12, 3, -2, -15, 5, 0};
    int v = 0;

    int idx = linear_search(a, a_size, v);
    if (idx != -1)
        std::cout << "Value " << v << " is on postition " << idx << std::endl;
    else
        std::cout << "There is no value " << v << " in the array" << std::endl;

    return 0;
}

int linear_search(int* arr, const int length, int val){
    for (int i = 0; i < length; i++){
        if (arr[i] == val) return i;
    }
    return -1;
}