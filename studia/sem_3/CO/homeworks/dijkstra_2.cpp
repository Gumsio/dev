#include <iostream>
#include <vector>
#include <queue>
#include <climits>
#include <unordered_set>

using namespace std;

// triples for priority queue
struct Triple {
    long long dist;     // distance from src to node
    int node;
    int n_nodes;        // number of nodes in current path from src to node

    Triple(long long x, int y, int z) : dist(x), node(y), n_nodes(z) {}
};

// for priority queue
class Comparator {
public:
    bool operator() (const Triple &a, const Triple &b) const {
        return a.dist > b.dist;
    }
};

// returns the biggest possbile number of nodes in the shortest possible path from src to dest
// if there is no path from src to dest, returns -1 
int max_path_len(vector<vector<pair<int, int>>> &adj, vector<bool> &mask, int src, int dest){
    if (!mask[src] || !mask[dest]) return -1;               // There is no path
    if (src == dest) return 1;                              // trivial case

    priority_queue< Triple, vector<Triple>, Comparator >    pq;                                 // priority queue (distance, node, number_of_nodes)
    vector<long long>                                       dist(adj.size(), LLONG_MAX);        // stores the shortest distances from src to every node at its index
    vector<int>                                             node_counter(adj.size(), -1);       // stores the biggest number of nodes in shortest path from src to every node

    dist[src] = 0;
    node_counter[src] = 1;
    pq.emplace(0, src, 1);

    while (!pq.empty()){
        auto [curr_dist, curr_node, curr_n] = pq.top();
        pq.pop();

        if (curr_dist > dist[curr_node]) continue;              // this path is outdated

        for (const auto &[next_node, next_w] : adj[curr_node]){
            long long next_dist = curr_dist + next_w;

            if (!mask[next_node]) continue;                     // this node is excluded
            
            if (next_dist < dist[next_node]){                   // shorter path found
                dist[next_node] = next_dist;
                node_counter[next_node] = curr_n + 1;
                pq.emplace(next_dist, next_node, curr_n + 1);
            }
            else if (next_dist == dist[next_node] && node_counter[next_node] < curr_n + 1){             // equaly short path but with more nodes
                node_counter[next_node] = curr_n + 1;
                pq.emplace(next_dist, next_node, curr_n + 1);
            }
        }
    }

    return node_counter[dest];
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;               // number of vertecies and edges
    cin >> n >> m;

    vector<vector<pair<int, int>>> adj(n);

    vector<bool> mask(n, true);             // mask[included_node] = true

    while (m--){
        int a, b, w;
        cin >> a >> b >> w;
        adj[a].push_back({b, w});
        adj[b].push_back({a, w});
    }

    int k;
    cin >> k;
    while (k--){
        int t;
        cin >> t;
        unordered_set<int> node_set; 
        while (t--){
            int x;
            cin >> x;
            node_set.insert(x);
            for (const auto &pair : adj[x])             // every neighbouring node is excluded
                mask[pair.first] = false;
        }

        int src, dest;
        cin >> src >> dest;

        cout << max_path_len(adj, mask, src, dest) << "\n";

        for (int x : node_set){             // sets mask array to original state
            for (const auto &pair : adj[x])
                mask[pair.first] = true;
        }
    }

    return 0;
}