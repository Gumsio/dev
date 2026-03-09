#include <iostream>
#include <vector>

using namespace std;

void rec_n_paths(vector<vector<int>>& adj, int k, int src, int len, vector<bool>& visited, int& counter){
    if (len == k){
        ++counter;
        return;
    }
    for (auto neigh : adj[src]){
        if (!visited[neigh]){
            visited[neigh] = true;
            rec_n_paths(adj, k, neigh, len+1, visited, counter);
            visited[neigh] = false;
        }
    }
}

int n_paths(vector<vector<int>>& adj, int size, int k){
    vector<bool> visited(size, false);
    int counter = 0;
    for (int i=0; i<size; i++){
        visited[i] = true;
        rec_n_paths(adj, k, i, 0, visited, counter);
        visited[i] = false;
    }
    return counter;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, k;
    cin >> n >> m >> k;

    vector<vector<int>> adj(n);

    while (m--){
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    cout << n_paths(adj, n, k);

    return 0;
}