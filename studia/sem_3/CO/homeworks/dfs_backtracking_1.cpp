#include <iostream>
#include <vector>

using namespace std;

void dfs_nest(vector<vector<int>>& adj, int src_nest, int len_nest, vector<bool>& visited, vector<bool>& visited_nest, long long& counter){
    // 2 disjoint paths found
    if (len_nest > 0) ++counter;

    for (int neigh : adj[src_nest]){
        // this path can't have nodes already used by itself or the original path
        if (!visited[neigh] && !visited_nest[neigh]){
            visited_nest[neigh] = true;
            dfs_nest(adj, neigh, len_nest+1, visited, visited_nest, counter);
            visited_nest[neigh] = false;
        }
    }
}

void dfs(vector<vector<int>>& adj, int src, int len, vector<bool>& visited, long long& counter){
    // if dfs found a path (at least two nodes with an edge), second dfs starts searching for another path
    if (len > 0){
        // visited vector for nested path
        vector<bool> visited_nest(adj.size(), false);
        // iterating through all possible nested path sources
        for (int src_nest=0; src_nest<adj.size(); src_nest++){
            if (!visited[src_nest]){
                visited_nest[src_nest] = true;
                dfs_nest(adj, src_nest, 0, visited, visited_nest, counter);
                visited_nest[src_nest] = false;
            }
        }
    }

    // normal dfs
    for (int neigh : adj[src]){
        if (!visited[neigh]){
            visited[neigh] = true;
            dfs(adj, neigh, len+1, visited, counter);
            visited[neigh] = false;
        }
    }
}

// counts number of disjoint paths
long long n_paths(vector<vector<int>>& adj){
    vector<bool> visited (adj.size(), false);
    long long counter = 0;
    for (int src=0; src<adj.size(); src++){
        visited[src] = true;
        dfs(adj, src, 0, visited, counter);
        visited[src] = false;
    }
    return counter;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;

    vector<vector<int>> adj(n);

    while(m--){
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    cout << n_paths(adj);

    return 0;
}