#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    while (t--){
        int n, k;
        cin >> ws;
        cin >> n >> k;
        
        // asnwer will be stored in a fixed size array
        int ans[n];

        vector< pair<int, int> > v(n); 

        cin >> ws;
        for (int i=0; i<n; i++){
            int x;
            cin >> x;
            
            // pairs of form (number, original_position)
            v[i] = {x, i};
        }

        sort(v.begin(), v.end());

        // finding k-th closest num for every num in set
        for (auto it = v.begin(); it != v.end(); it++){
            // iterators for the element in set to the left and to the right of the given element
            auto left_it = it - 1;
            auto right_it = it + 1;
        
            // stores an iterator of the j-th closest element to the given element
            auto jth_closest_it = it;
            for (int j=0; j<k; j++){
                // left iterator out of reach
                if (left_it == v.begin() - 1){
                    jth_closest_it = right_it++;
                }
                // right iterator out of reach
                else if (right_it == v.end()){
                    jth_closest_it = left_it--;
                }
                // both iterators in the reach
                else{
                    int left_diff = (*it).first - (*left_it).first;
                    int right_diff = (*right_it).first - (*it).first;

                    if (left_diff <= right_diff) jth_closest_it = left_it--;
                    else jth_closest_it = right_it++;
                }
            }
            // after the loop j-th closest element is in fact k-th closest element
            int diff = abs( (*it).first - (*jth_closest_it).first );

            // storing that difference in ans array at the original position of the element pointed by it iterator
            ans[ (*it).second ] = diff;

        }

        for (int j=0; j<n; j++){
           cout << ans[j] << " ";
        }
        cout << "\n";
    }

    return 0;
}