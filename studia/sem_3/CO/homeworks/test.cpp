#include <iostream>
#include <vector>
#include <queue>
#include <unordered_set>

using namespace std;

struct Triple {
    long long dist;
    int node;
    int n_nodes;
};

class Comparator {
public:
    bool operator() (Triple &a, Triple &b){
        if (a.dist >= b.dist) return true;
        return false;
    }
};

int main() {
    unordered_set<int> s;
    s.insert(2);
    s.insert(5);
    s.insert(1);
    s.insert(6);
    for (auto x : s){
        cout << x << " ";
    }
    cout << s.contains(2);
    return 0;
}