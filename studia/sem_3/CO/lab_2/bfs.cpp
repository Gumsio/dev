#include <iostream>
#include <vector>
#include <queue>

using namespace std;

vector<int> bfs(vector< vector<int> >& adj) {
    queue<int> q;
    vector<bool> visited(adj.size(), false);
    vector<int> res;
    int src = 0;

    visited[src] = true;
    q.push(src);

    while (!q.empty()){
        int curr = q.front();
        res.push_back(curr);
        q.pop();
        for (int neighbour : adj[curr]){
            if (!visited[neighbour]){
                visited[neighbour] = true;
                q.push(neighbour);
            }
        }
    }
    return res;
}

int main() {
    vector< vector<int> > adj = { {1}, {0, 2, 3}, {1, 3, 4}, {1, 2, 6}, {2, 6}, {6}, {3, 4, 5} };
    vector<int> v = bfs(adj);
    for (int x : v) cout << x << " ";
    cout << "\n";
    return 0;
}