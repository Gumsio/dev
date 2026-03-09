#include <iostream>
#include <sstream>
#include <set>

int main(){
    long n;
    std::cin >> n;
    std::set<long> num_set;

    for (int i=0; i<n; i++){
        char op;
        long num;
        std::cin >> std::ws;
        scanf("%c %ld", &op, &num);

        // adding
        if (op == '+'){
            // num is not in set
            if (!num_set.count(num)) num_set.insert(num);
        }

        //removing
        else{
            // num is in the set
            if (num_set.count(num)) num_set.erase(num);
        }

        // there are less than 10 elements
        if (num_set.size() < 10) printf("-1\n");
        else {
            // decrement pointer to the end ten times
            auto it = num_set.end();
            for (int k=0; k<10; k++) it--;
            printf("%ld\n", *it);
        }
    }
    return 0;
}