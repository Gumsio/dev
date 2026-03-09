#include <iostream>
#include <vector>
#include <queue>

using namespace std;

void bfs(vector< vector<int> >& adj, int src, vector<bool>& visited, vector<int>& res) {
    queue<int> q;
    q.push(src);
    visited[src] = true;

    while (!q.empty()){
        int curr = q.front();
        res.push_back(curr);
        q.pop();

        for (int neigh : adj[curr]){
            if (!visited[neigh]){
                q.push(neigh);
                visited[neigh] = true;
            }
        }
    }
}

vector<int> bfs_disconnected(vector< vector<int> >& adj) {
    // storing traversal
    vector<int> res;

    // vector of visited nodes
    vector<bool> visited(adj.size(), false);

    for (int i=0; i < adj.size(); i++){
        if (!visited[i]) bfs(adj, i, visited, res);
    }

    return res;
}

int main() {
    vector< vector<int> > adj = { {1}, {0, 2, 3}, {1, 3}, {1, 2}, {6}, {6}, {4, 5} };
    vector<int> v = bfs_disconnected(adj);
    for (int x : v) cout << x << " ";
    cout << "\n";
    return 0;
}