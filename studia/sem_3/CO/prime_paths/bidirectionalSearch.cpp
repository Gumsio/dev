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

Solution bidirectionalSearch() {
    static long long distForward[MAXN], distBackward[MAXN];
    static int parentForward[MAXN], parentBackward[MAXN];
    static uint16_t pathLenForward[MAXN], pathLenBackward[MAXN];
    static bool visitedForward[MAXN], visitedBackward[MAXN];
    
    fill(distForward, distForward + n, INF);
    fill(distBackward, distBackward + n, INF);
    fill(parentForward, parentForward + n, -1);
    fill(parentBackward, parentBackward + n, -1);
    fill(visitedForward, visitedForward + n, false);
    fill(visitedBackward, visitedBackward + n, false);
    fill(pathLenForward, pathLenForward + n, 0);
    fill(pathLenBackward, pathLenBackward + n, 0);
    
    distForward[src] = 0;
    pathLenForward[src] = 1;
    distBackward[dest] = 0;
    pathLenBackward[dest] = 1;
    
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pqForward, pqBackward;
    pqForward.push({0, src});
    pqBackward.push({0, dest});
    
    long long bestCost = INF;
    int meetingPoint = -1;
    
    while(!pqForward.empty() || !pqBackward.empty()) {
        if(!pqForward.empty()) {
            auto [d, u] = pqForward.top();
            pqForward.pop();
            
            if(!visitedForward[u]) {
                visitedForward[u] = true;
                
                if(visitedBackward[u]) {
                    long long totalCost = distForward[u] + distBackward[u];
                    if(totalCost < bestCost) {
                        bestCost = totalCost;
                        meetingPoint = u;
                    }
                }
                
                const uint16_t curLen = pathLenForward[u];
                const bool usePrime = isPrime[curLen];
                
                for(const Edge& e : adj[u]) {
                    if(visitedForward[e.to]) continue;
                    
                    long long w = usePrime ? (3LL * e.w2) : (long long)e.w1;
                    long long newDist = d + w;
                    
                    if(newDist < distForward[e.to]) {
                        distForward[e.to] = newDist;
                        parentForward[e.to] = u;
                        pathLenForward[e.to] = curLen + 1;
                        pqForward.push({newDist, e.to});
                    }
                }
            }
        }
        
        if(!pqBackward.empty()) {
            auto [d, u] = pqBackward.top();
            pqBackward.pop();
            
            if(!visitedBackward[u]) {
                visitedBackward[u] = true;
                
                if(visitedForward[u]) {
                    long long totalCost = distForward[u] + distBackward[u];
                    if(totalCost < bestCost) {
                        bestCost = totalCost;
                        meetingPoint = u;
                    }
                }
                
                for(const Edge& e : adj[u]) {
                    if(visitedBackward[e.to]) continue;
                    
                    long long w = (e.w1 + 3LL * e.w2) / 2; // Average cost
                    long long newDist = d + w;
                    
                    if(newDist < distBackward[e.to]) {
                        distBackward[e.to] = newDist;
                        parentBackward[e.to] = u;
                        pqBackward.push({newDist, e.to});
                    }
                }
            }
        }
    }
    
    if(meetingPoint == -1) return Solution();
    
    // Reconstruct path
    vector<int> forwardPath, backwardPath;
    
    for(int v = meetingPoint; v != -1; v = parentForward[v]) {
        forwardPath.push_back(v);
    }
    reverse(forwardPath.begin(), forwardPath.end());
    
    for(int v = parentBackward[meetingPoint]; v != -1; v = parentBackward[v]) {
        backwardPath.push_back(v);
    }
    
    vector<int> fullPath = forwardPath;
    fullPath.insert(fullPath.end(), backwardPath.begin(), backwardPath.end());
    
    // Calculate true cost
    long long trueCost = 0;
    for(int i = 0; i < fullPath.size() - 1; i++) {
        for(const Edge& e : adj[fullPath[i]]) {
            if(e.to == fullPath[i + 1]) {
                bool usePrime = isPrime[i + 1];
                trueCost += usePrime ? (3LL * e.w2) : (long long)e.w1;
                break;
            }
        }
    }
    
    return Solution(fullPath, trueCost);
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
        auto sol = bidirectionalSearch();
        if(sol.cost < best.cost) {
            best = sol;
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