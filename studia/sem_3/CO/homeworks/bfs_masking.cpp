#include <iostream>
#include <vector>
#include <queue>

using namespace std;

int bfs(vector<vector<int>>& adj, vector<bool>& mask, int src, int dest){
    vector<bool> visited(adj.size(), false);
    vector<int> depth(adj.size(), 0);

    visited[src] = true;

    queue<int> q;
    q.push(src);
    
    while (!q.empty()){
        int curr = q.front();
        q.pop();

        if (curr == dest) return depth[curr];

        for (int neigh : adj[curr]){
            if (mask[neigh] && !visited[neigh]){
                visited[neigh] = true;
                depth[neigh] = depth[curr] + 1;
                q.push(neigh);
            }
        }
    }
    return -1;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;

    vector<vector<int>> adj(n);
    vector<bool> mask(n, false);

    while (m--){
        int a, b;
        cin >> ws;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    int k;
    cin >> ws;
    cin >> k;

    while (k--){
        int t;
        cin >> ws;
        cin >> t;
        while (t--){
            int x;
            cin >> x;
            mask[x] = true;
        }
        int src, dest;
        cin >> ws;
        cin >> src >> dest;

        cout << bfs(adj, mask, src, dest) << "\n";
    }

    return 0;
}