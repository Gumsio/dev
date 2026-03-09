#include <iostream>
#include <vector>

using namespace std;

void dfs(vector<int>& weight, int src, int curr_sum, vector<bool>& visited, int& counter){
    if (curr_sum % 7 == 0) ++counter;

    for (int i=src+1; i<weight.size(); i++){
        if (!visited[i]){
            visited[i] = true;
            dfs(weight, i, curr_sum + weight[i], visited, counter);
            visited[i] = false;
        }
    }
}

int n_paths(vector<int>& weight){
    vector<bool> visited(weight.size(), false);
    int counter = 0;
    for (int i=0; i<weight.size(); i++){
        visited[i] = true;
        dfs(weight, i, weight[i], visited, counter);
        visited[i] = false;
    }
    return counter;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;

    vector<int> weight(n);

    cin >> ws;
    for (int i=0; i<n; i++){
        int w;
        cin >> w;
        weight[i] = w;
    }

    cout << n_paths(weight);

    return 0;
}