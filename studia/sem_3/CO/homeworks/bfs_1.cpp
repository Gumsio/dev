#include <iostream>
#include <vector>
#include <algorithm>
#include <queue>

using namespace std;

int bfs(vector<vector<int>> &adj, int src){
    vector<int> depth(adj.size(), 0);
    vector<bool> visited(adj.size(), false);
    queue<int> q;
    int max_depth = 0;
    
    visited[src] = true;
    q.push(src);

    while (!q.empty()){
        int curr = q.front();
        q.pop();

        for (int next : adj[curr]){
            if (!visited[next]){
                visited[next] = true;
                depth[next] = depth[curr] + 1;
                if (depth[next] > max_depth) max_depth = depth[next];
                q.push(next);
            }
        }
    }
    return max_depth;
}

int longest_shortest_path(vector<vector<int>> &adj){
    int counter = 0;
    for (int src=0; src < (int)adj.size(); src++){
        int depth = bfs(adj, src);
        if (depth > counter) counter = depth; 
    }
    return counter;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    
    vector<vector<int>> adj(n);

    while (m--){
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    cout << longest_shortest_path(adj);

    return 0;
}