#include <iostream>
#include <vector>
#include <queue>
#include <climits>

using namespace std;

int n_paths(vector<vector<pair<int, int>>>& adj, int src, int dest, vector<bool>& mask){
    // pairs (dist, node)
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    vector<long long> distance(adj.size(), LLONG_MAX);

    distance[src] = 0;
    pq.push({0, src});

    while (!pq.empty()){
        pair<long long, int> curr_pair = pq.top();
        long long curr_dist = curr_pair.first;
        int curr_node = curr_pair.second;
        pq.pop();

        if (curr_node == dest) return distance[dest];

        for (auto next_pair : adj[curr_node]){
            int next_node = next_pair.first;
            int next_w = next_pair.second;
            long long next_dist = curr_dist + next_w;
            if (mask[curr_node] ^ mask[next_node]){
                if (distance[next_node] > next_dist){
                    distance[next_node] = next_dist;
                    pq.push({next_dist, next_node});
                }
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

    // pairs (node, weight)
    vector<vector<pair<int, int>>> adj(n);

    while (m--){
        int a, b, w;
        cin >> ws;
        cin >> a >> b >> w;
        adj[a].push_back({b, w});
        adj[b].push_back({a, w});
    }

    int k;
    cin >> ws;
    cin >> k;

    while (k--){
        int n_nodes;
        cin >> ws >> n_nodes;

        vector<bool> mask(n, false);

        while (n_nodes--){
            int x;
            cin >> x;
            mask[x] = true;
        }

        int src, dest;
        cin >> ws;
        cin >> src >> dest;

        cout << n_paths(adj, src, dest, mask) << "\n";
    }

    return 0;
}