#include <iostream>
#include <vector>

using namespace std;

void dfs(vector<vector<int>>& adj, vector<int>& weight_arr, int src, int curr_sum, int curr_prod, vector<bool>& visited, long long& counter){
    // trunckating paths that won't lead to solution
    if (curr_sum >= 37) return;
    // solution found
    else if (curr_sum == curr_prod % 37) counter++;

    // normal dfs
    for (int neigh : adj[src]){
        if (!visited[neigh]){
            visited[neigh] = true;
            // adding weight to sum, multiplying product by the weight
            dfs(adj, weight_arr, neigh, curr_sum + weight_arr[neigh], curr_prod * weight_arr[neigh], visited, counter);
            visited[neigh] = false;
        }
    }
}

long long n_paths(vector<vector<int>>& adj, vector<int>& weight_arr){
    long long counter = 0;
    vector<bool> visited(adj.size(), false);

    // lunching dfs for every possible source
    for (int src=0; src<adj.size(); src++){
        visited[src] = true;
        dfs(adj, weight_arr, src, weight_arr[src], weight_arr[src], visited, counter);
        visited[src] = false;
    }

    return counter;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;

    vector<int> weight(n);
    vector<vector<int>> adj(n);

    for (int i=0; i<n; i++){
        int w;
        cin >> w;
        weight[i] = w;
    }

    while (m--){
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    cout << n_paths(adj, weight);

    return 0;
}