#include <bits/stdc++.h>
using namespace std;

const int MAXN = 100005;
const long long INF = 1e18;

struct Edge {
    int to, w1, w2;
};

vector<Edge> adj[MAXN];
bool isPrime[MAXN];
int n, m, src, dest;

void sievePrime(int n) {
    fill(isPrime, isPrime + n, true);
    isPrime[0] = isPrime[1] = false;
    for(int i = 4; i < n; i += 2) isPrime[i] = false;
    for(int i = 3; i * i < n; i += 2) {
        if(isPrime[i]) {
            for(int j = i * i; j < n; j += i + i) {
                isPrime[j] = false;
            }
        }
    }
}

struct Solution {
    vector<int> path;
    long long cost;
    Solution() : cost(INF) {}
    Solution(vector<int> p, long long c) : path(p), cost(c) {}
};

Solution dijkstraRandomized(mt19937& rng, double noise = 0.1) {
    long long dist[MAXN];
    int parent[MAXN];
    uint16_t pathLen[MAXN];
    bool vis[MAXN];
    
    fill(dist, dist + n, INF);
    fill(parent, parent + n, -1);
    fill(vis, vis + n, false);
    fill(pathLen, pathLen + n, 0);
    
    dist[src] = 0;
    pathLen[src] = 1;
    
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    pq.push({0, src});
    
    uniform_real_distribution<double> noiseDist(1.0 - noise, 1.0 + noise);
    
    while(!pq.empty()) {
        long long d = pq.top().first;
        int u = pq.top().second;
        pq.pop();
        
        if(vis[u]) continue;
        vis[u] = true;
        
        if(u == dest) break;
        
        uint16_t len = pathLen[u];
        bool prime = isPrime[len];
        
        // collect edges and add some randomness
        vector<pair<long long, int>> edges;
        for(Edge& e : adj[u]) {
            if(vis[e.to]) continue;
            
            long long weight = prime ? (3LL * e.w2) : (long long)e.w1;
            weight = (long long)(weight * noiseDist(rng));
            edges.push_back({d + weight, e.to});
        }
        
        shuffle(edges.begin(), edges.end(), rng);
        
        for(auto& edge : edges) {
            long long newD = edge.first;
            int v = edge.second;
            
            if(newD < dist[v]) {
                dist[v] = newD;
                parent[v] = u;
                pathLen[v] = len + 1;
                pq.push({newD, v});
            }
        }
    }
    
    if(dist[dest] == INF) return Solution();
    
    vector<int> path;
    int cur = dest;
    while(cur != -1) {
        path.push_back(cur);
        cur = parent[cur];
    }
    reverse(path.begin(), path.end());
    
    // calculate actual cost
    long long actualCost = 0;
    for(int i = 0; i < (int)path.size() - 1; i++) {
        for(Edge& e : adj[path[i]]) {
            if(e.to == path[i + 1]) {
                bool prime = isPrime[i + 1];
                actualCost += prime ? (3LL * e.w2) : (long long)e.w1;
                break;
            }
        }
    }
    
    return Solution(path, actualCost);
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    
    cin >> n >> m >> src >> dest;
    
    if(src == dest) {
        cout << "1\n" << src << "\n";
        return 0;
    }
    
    sievePrime(MAXN);
    
    for(int i = 0; i < m; i++) {
        int u, v, w1, w2;
        cin >> u >> v >> w1 >> w2;
        adj[u].push_back({v, w1, w2});
        adj[v].push_back({u, w1, w2});
    }
    
    mt19937 rng(2137);
    auto startTime = chrono::steady_clock::now();
    
    Solution best;
    
    while(chrono::duration<double>(chrono::steady_clock::now() - startTime).count() < 19.0) {
        double p = 0.0;
        while(p <= 0.3) {
            Solution s = dijkstraRandomized(rng, p);
            if(s.cost < best.cost) {
                best = s;
            }
            p += 0.05;
        }
    }
    
    if(best.cost < INF) {
        cout << best.path.size() << '\n';
        for(int i = 0; i < (int)best.path.size(); i++) {
            cout << best.path[i];
            if(i < (int)best.path.size() - 1) cout << ' ';
        }
        cout << '\n';
    } else {
        cout << "-1\n";
    }
    
    return 0;
}