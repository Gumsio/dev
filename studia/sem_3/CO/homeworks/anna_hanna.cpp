#include <iostream>
#include <set>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;

    set<int> points;

    while (n--){
        char op;
        int x;
        cin >> op >> x;

        if (op == '+'){
            points.insert(x);
        }
        else {
            points.erase(x);
        }

        if (points.size() <= 2){
            cout << -1 << "\n";
        }
        else {
            int dist_0 = *points.rbegin() - *points.begin();
            int dist_1 = *next(points.rbegin()) - *points.begin();
            int dist_2 = *points.rbegin() - *next(points.begin());

            vector<int> arr = {dist_0, dist_1, dist_2};
            sort(arr.begin(), arr.end());

            cout << arr[1] << "\n";
        }
    }

    return 0;
}