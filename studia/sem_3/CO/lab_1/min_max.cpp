#include <iostream>
#include <set>

int main() {
    long n;
    scanf("%ld", &n);

    std::set<long> num_set;

    for (int k=0; k<n; k++){
        char op;
        long num;
        std::cin >> std::ws;
        scanf("%c %ld", &op, &num);

        // adding
        if (op == '+'){
            if (!num_set.count(num)) num_set.insert(num);
        }

        // removing
        else {
            if (num_set.count(num)) num_set.erase(num);
        }
        printf("%ld %ld\n", *num_set.begin(), *(--num_set.end()));
    }
    return 0;
}