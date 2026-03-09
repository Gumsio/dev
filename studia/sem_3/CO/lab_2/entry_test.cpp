#include <iostream>
#include <vector>
#include <cmath>

using namespace std;

long long factorial (long n){
    long long res = 1;
    for (long i=1; i<=n; i++){
        res = res * i;
    }
    return res;
}

void rec_dfs(vector<vector<int>>& adj, int src, int curr_len, int goal_len, vector<bool>& visited, long& counter){
    if (curr_len == goal_len){
        ++counter;
    }
    else if (curr_len < goal_len){
        for (int neigh : adj[src]){
            if (!visited[neigh]){
                visited[neigh] = true;
                rec_dfs(adj, neigh, curr_len+1, goal_len, visited, counter);
                visited[neigh] = false;
            }
        }
    }
}

long dfs(vector<vector<int>>& adj){
    int size = (int) adj.size();
    vector<bool> visited_2(size, false);
    int goal_len = 2;
    long counter_2 = 0;
    for (int src=0; src<size; src++){
        rec_dfs(adj, src, 0, goal_len, visited_2, counter_2);
    }
    vector<bool> visited_1(size, false);
    goal_len = 1;
    long counter_1 = 0;
    for (int src=0; src<size; src++){
        rec_dfs(adj, src, 0, goal_len, visited_1, counter_1);
    }
    long long paths_of_2 = (factorial(counter_1)) / (factorial(2) * factorial(counter_1 - 2));
    return paths_of_2 - counter_2;
}

int main() {
    std::ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;

    vector<vector<int>> adj(n);

    cin >> n >> m;

    while(m--){
        int u, v;
        cin >> ws;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    long res = dfs(adj);

    cout << res;

    return 0;
}