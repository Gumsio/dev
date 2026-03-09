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

Solution dijkstraRandomized(mt19937& rng, double perturbation = 0.1) {
    static long long dist[MAXN];
    static int parent[MAXN];
    static uint16_t pathLen[MAXN];
    static bool visited[MAXN];
    static int lastSeen[MAXN];
    static int runId = 1;

    ++runId;
    if(runId == 0) {
        memset(lastSeen, 0, sizeof(lastSeen));
        runId = 1;
    }

    auto ensureInit = [&](int v) {
        if(lastSeen[v] != runId) {
            lastSeen[v] = runId;
            dist[v] = INF;
            parent[v] = -1;
            pathLen[v] = 0;
            visited[v] = false;
        }
    };
    auto getDist = [&](int v)-> long long {
        return (lastSeen[v] == runId) ? dist[v] : INF;
    };
    auto setDist = [&](int v, long long val) {
        ensureInit(v);
        dist[v] = val;
    };
    auto wasVisited = [&](int v)-> bool {
        return (lastSeen[v] == runId) && visited[v];
    };
    auto setVisited = [&](int v) {
        ensureInit(v);
        visited[v] = true;
    };
    auto getParent = [&](int v)->int {
        return (lastSeen[v] == runId) ? parent[v] : -1;
    };
    auto setParent = [&](int v, int p) {
        ensureInit(v);
        parent[v] = p;
    };
    auto getPathLen = [&](int v)->uint16_t {
        return (lastSeen[v] == runId) ? pathLen[v] : 0;
    };
    auto setPathLen = [&](int v, uint16_t len) {
        ensureInit(v);
        pathLen[v] = len;
    };

    ensureInit(src);
    setDist(src, 0);
    setPathLen(src, 1);

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    pq.push({0, src});

    uniform_real_distribution<double> perturbDist(1.0 - perturbation, 1.0 + perturbation);
    
    while(!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();

        if(wasVisited(u)) continue;
        setVisited(u);

        if(u == dest) break;

        const uint16_t curLen = getPathLen(u);
        const bool usePrime = isPrime[curLen];

        vector<pair<long long, int>> edges;
        edges.reserve(adj[u].size());
        for(const Edge& e : adj[u]) {
            if(wasVisited(e.to)) continue;

            long long w = usePrime ? (3LL * e.w2) : (long long)e.w1;
            w = (long long)(w * perturbDist(rng));
            edges.push_back({d + w, e.to});
        }

        shuffle(edges.begin(), edges.end(), rng);

        for(auto [newDist, v] : edges) {
            if(newDist < getDist(v)) {
                setDist(v, newDist);
                setParent(v, u);
                setPathLen(v, curLen + 1);
                pq.push({newDist, v});
            }
        }
    }

    if(getDist(dest) == INF) return Solution();

    vector<int> path;
    for(int v = dest; v != -1; v = getParent(v)) {
        path.push_back(v);
    }
    reverse(path.begin(), path.end());

    long long trueCost = 0;
    for(int i = 0; i < (int)path.size() - 1; i++) {
        for(const Edge& e : adj[path[i]]) {
            if(e.to == path[i + 1]) {
                bool usePrime = isPrime[i + 1];
                trueCost += usePrime ? (3LL * e.w2) : (long long)e.w1;
                break;
            }
        }
    }

    return Solution(path, trueCost);
}

struct CompareSolution {
    bool operator()(const Solution& a, const Solution& b) {
        return a.cost < b.cost;
    }
};
long long calculateTrueCost(const vector<int>& path) {
    if (path.empty()) {
        return INF;
    }
    long long trueCost = 0;
    for (int i = 0; i < path.size() - 1; i++) {
        bool edgeFound = false;
        for (const Edge& e : adj[path[i]]) {
            if (e.to == path[i + 1]) {
                bool usePrime = isPrime[i + 1];
                trueCost += usePrime ? (3LL * e.w2) : (long long)e.w1;
                edgeFound = true;
                break;
            }
        }
        if (!edgeFound) return INF;
    }
    return trueCost;
}

Solution mutatePath(const Solution& solution, int i, int j, int maxLengthDifference, mt19937& rng, double perturbation) {
    const vector<int>& p = solution.path;

    int startNode = p[i];
    int endNode = p[j];
    int originalEdgeCount = j - i;
    int maxNewEdgeCount = originalEdgeCount + maxLengthDifference;

    static bool forbidden[MAXN];
    static long long dist[MAXN];
    static int parent[MAXN];
    static int edgeLen[MAXN];

    fill(dist, dist + MAXN, INF);
    fill(parent, parent + MAXN, -1);
    fill(edgeLen, edgeLen + MAXN, -1);
    fill(forbidden, forbidden + MAXN, false);

    for (int k = 0; k < i; k++) {
        forbidden[p[k]] = true;
    }
    for (int k = j + 1; k < p.size(); k++) {
        forbidden[p[k]] = true;
    }

    uniform_real_distribution<double> perturbDist(1.0 - perturbation, 1.0 + perturbation);

    priority_queue<tuple<long long, int, int>, 
                   vector<tuple<long long, int, int>>, 
                   greater<tuple<long long, int, int>>> pq;

    dist[startNode]=0;
    parent[startNode]=-1;
    edgeLen[startNode]=0;
    pq.push({0, startNode, 0});

    long long bestCostToEnd = INF;

    while (!pq.empty()) {
        auto [d, u, len] = pq.top();
        pq.pop();

        if (d > dist[u]) {
            continue;
        }

        if (u == endNode) {
            bestCostToEnd = min(bestCostToEnd, d);
             if (u == endNode) {
                bestCostToEnd = min(bestCostToEnd, d);
                continue;
            }
        }

        if (len + 1 > maxNewEdgeCount) {
            continue;
        }

        int pathLenTo_u = (i + 1) + len;
        bool usePrime = isPrime[pathLenTo_u];

        for (const Edge& e : adj[u]) {
            int v = e.to;

            if (v != endNode && forbidden[v]) {
                continue;
            }

            long long w = usePrime ? (3LL * e.w2) : (long long)e.w1;
            w = (long long)(w * perturbDist(rng)); 
            
            long long newDist = d + w;
            int newLen = len + 1;

            if (newDist < dist[v]) {
                dist[v] = newDist;
                parent[v] = u;
                edgeLen[v] = newLen;
                pq.push({newDist, v, newLen});
            }
        }
    }

    if (bestCostToEnd == INF) {
        return Solution(); 
    }

    if (dist[endNode] == INF) { 
         return Solution();
    }

    vector<int> newSubPath;
    for (int curr = endNode; curr != -1; curr = parent[curr]) {
        newSubPath.push_back(curr);
        if (curr == startNode) break; 
    }
    
    if (newSubPath.empty() || newSubPath.back() != startNode) {
        return Solution();
    }
    reverse(newSubPath.begin(), newSubPath.end());

    vector<int> newFullPath;
    for (int k = 0; k < i; k++) {
        newFullPath.push_back(p[k]);
    }
    newFullPath.insert(newFullPath.end(), newSubPath.begin(), newSubPath.end());
    for (int k = j + 1; k < p.size(); k++) {
        newFullPath.push_back(p[k]);
    }

    long long newFullCost = calculateTrueCost(newFullPath);
    return Solution(newFullPath, newFullCost);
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
    auto start = chrono::steady_clock::now();
    
    const int MAX_BEST_SOLUTIONS = 3;
    priority_queue<Solution, vector<Solution>, CompareSolution> bestSolutions;

    auto updateBestSolutions = [&](const Solution& sol) {
        if (sol.cost == INF) {
            return;
        }

        if (bestSolutions.size() < MAX_BEST_SOLUTIONS) {
            bestSolutions.push(sol);
        }
        else if (sol.cost < bestSolutions.top().cost) {
            bestSolutions.pop();
            bestSolutions.push(sol);
        }
    };

    mt19937 rng(2137);
    double perturbation = 0.05;
    for (int i = 1; i <= 6; i++) {
        updateBestSolutions(dijkstraRandomized(rng, perturbation));
        perturbation += 0.05;
    }
    auto time_limit = start + chrono::duration<double>(19.1);
    while (chrono::steady_clock::now() < time_limit) {
        if (bestSolutions.empty()) break;

        vector<Solution> solutionsToTry;
        auto tempQueue = bestSolutions;
        while (!tempQueue.empty()) {
            solutionsToTry.push_back(tempQueue.top());
            tempQueue.pop();
        }
        
        for (const auto& sol : solutionsToTry) {
            if (chrono::steady_clock::now() >= time_limit) break;
            int pathLen = sol.path.size();
            if (pathLen < 4) continue; 
            int maxSubLen = max(2, (int)(0.25 * pathLen));
            int subPathLen = (rng() % (maxSubLen - 2 + 1)) + 2; 
            int i = rng() % (pathLen - subPathLen);
            int j = i + subPathLen;
            double randomPert = (rng() % 20) / 100.0;
            Solution mutation = mutatePath(sol, i, j, 2 , rng, randomPert);

            if (mutation.cost < bestSolutions.top().cost) {
                updateBestSolutions(mutation);
                break;
            }
        }
    }

    Solution best; 
    while (!bestSolutions.empty()) {
        Solution current = bestSolutions.top();
        bestSolutions.pop();
        
        if (current.cost < best.cost) {
            best = current;
        }
    }
    if (best.cost < INF) {
        cout << best.path.size() << '\n';
        for (int i = 0; i < best.path.size(); i++) {
            cout << best.path[i];
            if (i < best.path.size() - 1) cout << ' ';
        }
        cout << '\n';
    } else {
        cout << "-1\n";
    }
    return 0;
}