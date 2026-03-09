#include <iostream>
#include <vector>
#include <queue>    
#include <climits>
#include <algorithm>
#include <random>
#include <chrono>

using namespace std;

const double TIME_LIMIT = 29.8;
const int SEED = 2137;
const int TIME_ITER_COUNTER = 100;
const int DECAY_ITER_COUNTER = 100;
const double NOISE_VARIANCE = 0.2;
const double LEARNING_RATE = 10;
const double DECAY_RATE = 0.975;

struct Edge {
    int v;
    int id;
};

struct EdgeInfo {
    int id;
    double score;
};

int n, m;
int source_node, target_node;
vector<vector<Edge>> inc;

vector<int> current_weights;
vector<int> best_weights;
long long best_dist = -1;

vector<double> edge_scores;

struct State {
    int u;
    long long dist;
    bool operator>(const State& other) const { return dist > other.dist; }
};

// returns (shortest distance, path edges)
pair<long long, vector<int>> get_shortest_path(const vector<int>& weights) {
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<long long> dist(n, LLONG_MAX);
    vector<int> parent_edge(n, -1);
    vector<int> parent_node(n, -1);

    dist[source_node] = 0;
    pq.push({source_node, 0});

    while (!pq.empty()) {
        State curr = pq.top();
        pq.pop();
        
        int u = curr.u;
        if (curr.dist > dist[u]) continue;
        if (u == target_node) break; 

        for (const auto& e : inc[u]) {
            long long new_dist = curr.dist + weights[e.id];
            if (new_dist < dist[e.v]) {
                dist[e.v] = new_dist;
                parent_edge[e.v] = e.id;
                parent_node[e.v] = u;
                pq.push({e.v, new_dist});
            }
        }
    }

    if (dist[target_node] == LLONG_MAX) return {-1, {}};

    vector<int> path;
    int curr = target_node;
    while (curr != source_node) {
        int p_edge = parent_edge[curr];
        if (p_edge != -1) {
            path.push_back(p_edge);
            curr = parent_node[curr];
        }
        else break;
    }

    return {dist[target_node], path};
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    auto start_time = std::chrono::steady_clock::now();

    cin >> n >> m;
    cin >> source_node >> target_node;

    inc.resize(n);
    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        inc[u].push_back({v, i});
        inc[v].push_back({u, i});
    }

    current_weights.resize(m);
    edge_scores.resize(m);
    
    for (int i = 0; i < m; ++i) {
        cin >> current_weights[i];
        edge_scores[i] = current_weights[i]; 
    }

    best_weights = current_weights;
    
    best_dist = get_shortest_path(current_weights).first;

    mt19937 rng(SEED);
    double noise_magnitude = (double)m * NOISE_VARIANCE;
    uniform_real_distribution<double> noise_distribution(-noise_magnitude, noise_magnitude);
    
    vector<pair<double, int>> sorted_edge_scores(m);

    for (int iter=0; ; iter++) {
        if (!(iter % TIME_ITER_COUNTER)) {
            auto now = std::chrono::steady_clock::now();
            if (std::chrono::duration_cast<std::chrono::duration<double>>(now - start_time).count() > TIME_LIMIT) break;
        }

        for(int i=0; i<m; i++) {
            sorted_edge_scores[i] = {edge_scores[i] + noise_distribution(rng), i};
        }

        sort(sorted_edge_scores.begin(), sorted_edge_scores.end());

        for(int i=0; i<m; i++) {
            current_weights[sorted_edge_scores[i].second] = i+1;
        }

        auto [d, path] = get_shortest_path(current_weights);

        if (d > best_dist) {
            best_dist = d;
            best_weights = current_weights;
        }

        double l_factor = (double)m * LEARNING_RATE; 
        for (int edge_idx : path) {
            edge_scores[edge_idx] += l_factor;
        }

        if (!(iter % DECAY_ITER_COUNTER)) {
            for(int i=0; i<m; i++) {
                edge_scores[i] *= DECAY_RATE; 
            }
        }
    }

    for (int i=0; i<m; i++) cout << best_weights[i] << " ";

    return 0;
}