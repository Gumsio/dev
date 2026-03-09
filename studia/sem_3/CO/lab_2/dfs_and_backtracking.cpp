#include <iostream>
#include <vector>

using namespace std;

void rec_dfs(vector<vector<int>>& adj, int goal_len, int len, int src, vector<bool>& visited, int& counter){
    if (len == goal_len){
        ++counter;
    }
    else if (len < goal_len){
        for (int neigh : adj[src]){
            if (!visited[neigh]){
                visited[neigh] = true;
                len += 1;
                rec_dfs(adj, goal_len, len, neigh, visited, counter);
                visited[neigh] = false;
                len -= 1;
            }
        }
    }
}

int dfs_path_counter(vector<vector<int>>& adj, int goal_len){
    vector<bool> visited(adj.size(), false);
    int counter = 0;
    for (int src=0; src<adj.size(); src++){
        visited[src] = true;
        rec_dfs(adj, goal_len, 0, src, visited, counter);
        visited[src] = false;
    }
    return counter;
}

int main(){
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);

    vector<vector<int>> adj(n);

    while (m--){
        int x, y;
        cin >> ws;
        scanf("%d %d", &x, &y);
        adj[x].push_back(y);
        adj[y].push_back(x);
    }
    int n_paths = dfs_path_counter(adj, k);
    cout << n_paths << endl;
    return 0;
}