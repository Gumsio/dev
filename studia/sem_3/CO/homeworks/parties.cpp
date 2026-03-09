#include <iostream>
#include <vector>

using namespace std;

void rec_n_parties(vector<vector<int>>& adj, int src, vector<bool>& visited){
    for (auto neigh : adj[src]){
        if (!visited[neigh]){
            visited[neigh] = true;
            rec_n_parties(adj, neigh, visited);
        }
    }
}

int n_parties(vector<vector<int>>& adj, int size){
    int counter = 0;
    vector<bool> visited(size, false);

    for (int v=0; v<size; v++){
        if (!visited[v]){
            visited[v] = true;
            ++counter;
            rec_n_parties(adj, v, visited);
        }
    }
    return counter;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    int n_vert, n_edge;
    cin >> n_vert >> n_edge;

    vector<vector<int>> adj(n_vert);

    while (n_edge--){
        int a, b;
        cin >> ws;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    cout << n_parties(adj, n_vert) << endl;

    return 0;
}