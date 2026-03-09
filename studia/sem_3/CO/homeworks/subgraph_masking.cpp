#include <iostream>
#include <vector>
#include <queue>

using namespace std;

int shortest_path(vector<vector<int>> &adj, vector<bool> &mask, int src, int dest){
    if (!mask[src] || !mask[dest]) return -1;

    vector<bool> visited(adj.size(), false);
    visited[src] = true;

    vector<int> dist(adj.size());
    dist[src] = 0;

    queue<int> q;
    q.push(src);

    while (!q.empty()){
        int curr = q.front();
        q.pop();

        if (curr == dest) return dist[dest];

        for (int next : adj[curr]){
            if (!visited[next] && mask[next]){
                visited[next] = true;
                dist[next] = dist[curr] + 1;
                q.push(next);
            }
        }
    }

    return -1;
}

int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;

    vector<vector<int>> adj(n);

    while (m--){
        int v, u;
        cin >> v >> u;
        adj[v].push_back(u);
        adj[u].push_back(v);
    }

    int k;
    cin >> k;

    while (k--){
        vector<bool> mask(n, false);

        int t;
        cin >> t;

        while (t--){
            int x;
            cin >> x;
            mask[x] = true;
        }

        int src, dest;
        cin >> src >> dest;

        cout << shortest_path(adj, mask, src, dest) << "\n";
    }

    return 0;
}