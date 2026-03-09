    #include <iostream>
    #include <set>

    int main(){
        int n;
        std::cin >> n;

        std::multiset<long> num_set;

        for (int i=0; i<n; i++){
            char op;
            long num;
            std::cin >> std::ws;
            scanf("%c %ld", &op, &num);

            // adding
            if (op == '+') num_set.insert(num);

            // removing
            else if (num_set.count(num)) num_set.erase(num_set.find(num));

            // set has less than 10 elements
            if (num_set.size() < 10) printf("-1\n");

            // set has at least 10 elements
            else{
                auto it = num_set.begin();
                for (int k=0; k<9; k++) it++;
                printf("%ld\n", *it);
            }
        }
        return 0;
    }