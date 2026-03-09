#include <iostream>
#include <vector>

using namespace std;

bool rec_dfs(vector<vector<int>>& adj, int src, int goal, vector<bool>& visited, vector<int>& res){
    if (src == goal) return true;
    for (int neigh : adj[src]){
        if(!visited[neigh]){
            visited[neigh] = true;
            res.push_back(neigh);
            bool found = rec_dfs(adj, neigh, goal, visited, res);
            if (found) return true;
            visited[neigh] = false;
            res.pop_back();
        }
    }
    return false;
}

vector<int> dfs(vector<vector<int>>& adj, int src, int goal){
    vector<bool> visited(adj.size(), false);
    vector<int> res;
    visited[src] = true;
    res.push_back(src);
    bool found = rec_dfs(adj, src, goal, visited, res);
    if (found) return res;
    return {};
}

int main(){
    vector<vector<int>> adj = {{1}, {0, 2, 3}, {1, 3}, {1, 2, 4}, {3, 5}, {4, 6, 8}, {5, 7}, {6}, {5, 9, 10}, {8}, {8}};
    vector<int> path = dfs(adj, 0, 7);
    for (int x : path) cout << x << " ";
    cout << "\n";
    return 0;
}