#include <iostream>
#include <vector>
#include <queue>
#include <climits>

using namespace std;
typedef pair<long long, long long> pll;


// returns number of shortest paths between src and dest
// uses dijkstra algorithm
long long shortest_path_num(vector<vector<pll>>& adj, long long size, long long src, long long dest){
    // stores number of shortest paths from src to each node
    vector<long long> count(size, 0);
    
    // stores pairs (distance, node)
    priority_queue<pll, vector<pll>, greater<pll>> pq;
    // stores distance from src to the given node
    vector<long long> dist(size, LLONG_MAX);

    // starting with source
    dist[src] = 0;
    count[src] = 1;
    pq.push({0, src});

    while (!pq.empty()){
        long long curr_dist = pq.top().first;
        long long curr_node = pq.top().second;
        pq.pop();

        if (curr_dist > dist[curr_node]) continue;

        for (auto& next : adj[curr_node]){
            long long next_node = next.first;
            long long next_weight = next.second;
            if (curr_dist + next_weight < dist[next_node]){
                dist[next_node] = curr_dist + next_weight;
                count[next_node] = count[curr_node];
                pq.push({curr_dist + next_weight, next_node});
            }
            else if (curr_dist + next_weight == dist[next_node]){
                count[next_node] += count[curr_node];
            }
        }
    }

    return count[dest];
}


int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    long long n_test;
    cin >> n_test;

    while (n_test--){
        long long n, m;
        cin >> ws;
        cin >> n >> m;

        // adjacency list representation
        // pairs are (node, weight)
        vector<vector<pll>> adj(n);

        long long src, dest;
        cin >> ws;
        cin >> src >> dest;

        while (m--){
            long long a, b, w;
            cin >> ws;
            cin >> a >> b >> w;
            adj[a].push_back({b, w});
            adj[b].push_back({a, w});
        }
        
        long long res = shortest_path_num(adj, n, src, dest);
        cout << res << endl;
    }

    return 0;
}