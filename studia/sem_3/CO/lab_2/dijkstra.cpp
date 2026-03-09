#include <iostream>
#include <queue>
#include <vector>
#include <climits>
#include <algorithm>

using namespace std;
typedef pair<int, int> pii;


// returns the shortest path from src to dest
vector<int> dijkstra(vector<vector<pii>>& adj, int size, int src, int dest){
    // min-heap to store (distance, node)
    priority_queue<pii, vector<pii>, greater<pii>> pq;
    // stores smallest distance from src to a given node and predecessor int the path
    vector<pii> dist(size, {INT_MAX, -1});
    dist[src] = {0, -1};

    pq.push({dist[src].first, src});

    while (!pq.empty()){
        int curr_node = pq.top().second;
        int curr_dist = pq.top().first;
        pq.pop();

        // better path to curr_node allready found
        if (curr_dist > dist[curr_node].first) continue;

        // searching through neighbourhood of curr_node
        for (auto& next : adj[curr_node]){
            int next_node = next.first;
            int next_weight = next.second;
            // better path found
            if (curr_dist + next_weight < dist[next_node].first){
                dist[next_node] = {curr_dist + next_weight, curr_node};
                pq.push({curr_dist + next_weight, next_node});
            }
        }
    }

    // recreating the shortest path
    int curr_node = dest;
    vector<int> res;
    while (curr_node != src){
        res.insert(res.begin(), curr_node);
        curr_node = dist[curr_node].second;
    }
    res.insert(res.begin(), src);
    return res;
}


// prints contents of vector v to the standard output
void print(vector<int>& v){
    for (auto i = v.begin(); i != v.end(); i++){
        cout << *i << " ";
    }
    cout << endl;
}


int main(){
    const int size = 6;

    // adjacency list representation
    // pairs are (node, weight)
    vector<vector<pii>> adj(size);

    adj[0].push_back({1, 2});
    adj[0].push_back({3, 8});
    adj[1].push_back({0, 2});
    adj[1].push_back({3, 5});
    adj[1].push_back({4, 6});
    adj[2].push_back({4, 9});
    adj[2].push_back({5, 3});
    adj[3].push_back({0, 8});
    adj[3].push_back({1, 5});
    adj[3].push_back({4, 3});
    adj[3].push_back({5, 2});
    adj[4].push_back({1, 6});
    adj[4].push_back({2, 9});
    adj[4].push_back({3, 3});
    adj[4].push_back({5, 1});
    adj[5].push_back({2, 3});
    adj[5].push_back({3, 2});
    adj[5].push_back({4, 1});
    
    vector<int> path = dijkstra(adj, size, 0, 2);
    print(path);
    
    return 0;
}