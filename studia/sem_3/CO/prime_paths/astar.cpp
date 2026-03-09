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

Solution aStarSearch(int heuristicType = 0) {
    static long long dist[MAXN];
    static int parent[MAXN];
    static uint16_t pathLen[MAXN];
    static bool visited[MAXN];
    
    fill(dist, dist + n, INF);
    fill(parent, parent + n, -1);
    fill(visited, visited + n, false);
    fill(pathLen, pathLen + n, 0);
    
    auto heuristic = [&](int node) -> long long {
        if(heuristicType == 0) return 0;
        if(heuristicType == 1) return abs(node - dest); 
        return 0;
    };
    
    dist[src] = 0;
    pathLen[src] = 1;
    
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    pq.push({heuristic(src), src});
    
    while(!pq.empty()) {
        auto [f, u] = pq.top();
        pq.pop();
        
        if(visited[u]) continue;
        visited[u] = true;
        
        if(u == dest) break;
        
        const uint16_t curLen = pathLen[u];
        const bool usePrime = isPrime[curLen];
        
        for(const Edge& e : adj[u]) {
            if(visited[e.to]) continue;
            
            long long w = usePrime ? (3LL * e.w2) : (long long)e.w1;
            long long newDist = dist[u] + w;
            
            if(newDist < dist[e.to]) {
                dist[e.to] = newDist;
                parent[e.to] = u;
                pathLen[e.to] = curLen + 1;
                pq.push({newDist + heuristic(e.to), e.to});
            }
        }
    }
    
    if(dist[dest] == INF) return Solution();
    
    vector<int> path;
    for(int v = dest; v != -1; v = parent[v]) {
        path.push_back(v);
    }
    reverse(path.begin(), path.end());
    
    return Solution(path, dist[dest]);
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
    auto start = chrono::steady_clock::now();
    
    Solution best;
    
    
    while(chrono::duration<double>(chrono::steady_clock::now() - start).count() < 18.0) {
        for(int h = 0; h <= 1; h++) {
            auto sol = aStarSearch(h);
            if(sol.cost < best.cost) {
                best = sol;
            }
        }
    }
    
    
    if(best.cost < INF) {
        cout << best.path.size() << '\n';
        for(int i = 0; i < best.path.size(); i++) {
            cout << best.path[i];
            if(i < best.path.size() - 1) cout << ' ';
        }
        cout << '\n';
    } else {
        cout << "-1\n";
    }
    
    return 0;
}