#include <iostream>
#include <vector>

using namespace std;

void rec_dfs(vector<vector<int>>& adj, int src, vector<bool>& visited, vector<int>& res){
    visited[src] = true;
    res.push_back(src);
    for (int x : adj[src]){
        if (!visited[x]) rec_dfs(adj, x, visited, res);
    }
}

vector<int> dfs(vector<vector<int>>& adj){
    vector<int> res;
    vector<bool> visited(adj.size(), false);
    rec_dfs(adj, 0, visited, res);
    return res;
}

int main(){
    vector< vector<int> > adj = { {1}, {0, 2, 3}, {1, 3, 4}, {1, 2, 6}, {2, 6}, {6}, {3, 4, 5} };
    vector<int> v = dfs(adj);
    for (int a : v) cout << a << " ";
    cout << endl;
    return 0;
}