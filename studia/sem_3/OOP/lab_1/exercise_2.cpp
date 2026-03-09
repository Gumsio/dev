#include <iostream>
#include <vector>

int* identify(int& ref, int* ptr1, int* ptr2, int* ptr3, int* ptr4)
{
    if (ptr1 == &ref) return ptr1;
    if (ptr2 == &ref) return ptr2;
    if (ptr3 == &ref) return ptr3;
    if (ptr4 == &ref) return ptr4;
    return nullptr;
}

int main()
{
    int ptr_id;
    std::cin >> ptr_id;
    int a = 27;
    
    int** arr_ptr = new int*[4];
    if (ptr_id >= 0 && ptr_id < 4)
    {
        arr_ptr[ptr_id] = &a;
    }
    
    int* result = identify(a, arr_ptr[0], arr_ptr[1], arr_ptr[2], arr_ptr[3]);
    
    if (result != nullptr)
    {
        std::cout << *result << std::endl;
    }
    else
    {
        std::cout << 0 << std::endl;
    }
    return 0;
}