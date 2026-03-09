#include <iostream>
#include <vector>
#include <queue>

using namespace std;

int bfs(vector<vector<int>>& adj, int size, vector<bool>& mask, int src, int dest){
    vector<bool> visited(size, false);
    vector<int> depth(size);
    queue<int> q;
    
    visited[src] = true;
    depth[src] = 0;
    q.push(src);
    while (!q.empty()){
        int curr = q.front();
        q.pop();

        if (curr == dest) return depth[dest];

        for (int next : adj[curr]){
            if (mask[next] && !visited[next]){
                visited[next] = true;
                depth[next] = depth[curr] + 1;
                q.push(next); 
            }
        }
    }
    return -1;
}

int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n_vertices, n_edges; 
    cin >> n_vertices >> n_edges;

    vector<vector<int>> adj(n_vertices);

    while (n_edges--){
        int x, y;
        cin >> ws;
        cin >> x >> y;

        adj[x].push_back(y);
        adj[y].push_back(x);
    }

    int n_queries;
    cin >> ws;
    cin >> n_queries;

    while (n_queries--){
        // mask of nodes which induce subgraph
        vector<bool> mask(n_vertices, false);

        // reading the mask
        int n_num;
        cin >> ws;
        cin >> n_num;
        while (n_num--){
            int a;
            cin >> a;
            mask[a] = true;
        }

        int src, dest;
        cin >> ws >> src >> dest;

        int dist = bfs(adj, n_vertices, mask, src, dest);
        cout << dist << endl;
    }

    return 0;
}