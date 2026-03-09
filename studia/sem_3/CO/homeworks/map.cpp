#include <cmath>
#include <cstdio>
#include <vector>
#include <iostream>
#include <algorithm>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <cmath>
using namespace std;


int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--){
        int n, m;
        cin >> n >> m;
        
        unordered_set<int> curr;
        vector<bool> map(2137, false);
        
        cin >> ws;
        while (m--){
            int x;
            cin >> x;
            if (curr.find(x) == curr.end()) curr.insert(x);
            else curr.erase(x);
            long long hash = 0;
            for (auto x : curr) {
                hash += (2131*(x+1) + 2111*(x+1)*x + 2113*(x+1)*(x+2)*(x+3));
            }
            hash = abs(hash) % 2137;
            if (map[hash]) cout << 1 << " ";
            else {
                map[hash] = true;
                cout << 0 << " ";
            }
        }
        cout << "\n";
    }
}