#include <iostream>
#include <string>
#include <sstream>
#include <set>

int main(){
    long n;
    std::cin >> n;

    std::cin >> std::ws;

    std::string buff;
    std::getline(std::cin, buff);
    std::stringstream ss(buff);

    std::multiset<long> num_set;

    for (long i=0; i<n; i++){
        std::string token;
        std::getline(ss, token, ' ');

        long num = stoi(token);

        // adding
        if (num > 0){
            num_set.insert(num);
            std::cout << *num_set.begin() << ' ';
        }
        // removing
        else{
            // for absolute value
            num = -num;
            // num is in set
            if (num_set.count(num)) num_set.erase(num_set.find(num));
            // set is empty
            if (num_set.begin() == num_set.end()) std::cout << 0 << ' ';
            else std::cout << *num_set.begin() << ' ';
        }
    }
    return 0;
}