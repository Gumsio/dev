#include <iostream>
#include <vector>

namespace value
{
    int gcd(int a, int b)
    {
        if (a == 0) return b;
        if (b == 0) return a;
        if (a == b) return a;
        if (a > b) return gcd(a-b, b);
        return gcd(a, b-a);
    }
}

namespace reference
{
    void gcd(int a, int b, int& result)
    {
        if (a == 0) result = b;
        else if (b == 0) result = a;
        else{
            if (b > a){
                int tmp = a;
                a = b;
                b = tmp;
            }

            int r = a % b;
            while (r != 0){
                a = b;
                b = r;
                r = a % b;
            }
            result = b;
        }
    }
}

namespace pointer
{
    void gcd(int a, int b, int* result)
    {
        if (result != nullptr){
            if (a == 0) *result = b;
            else if (b == 0) *result = a;
            else{
                if (b > a){
                    int tmp = a;
                    a = b;
                    b = tmp;
                }

                int r = a % b;
                while (r != 0){
                    a = b;
                    b = r;
                    r = a % b;
                }
                *result = b;
            }
        }
    }
}

int main()
{
    int a, b, c;
    std::cin >> a >> b >> c;
    int* result = &c;
    if (c == 0)
    {
        result = nullptr;
    }
    
    //by value
    std::cout << value::gcd(a, b) << std::endl;
    //by reference
    reference::gcd(a, b, c);
    std::cout << c << std::endl;
    //by pointer
    pointer::gcd(a, b, result);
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