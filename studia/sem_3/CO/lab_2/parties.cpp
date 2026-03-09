#include <iostream>
#include <queue>
#include <vector>

using namespace std;

void bfs(vector< vector<long> >& adj, long src, vector<bool>& visited) {
    queue<long> q;
    q.push(src);
    visited[src] = true;

    while (!q.empty()){
        long curr = q.front();
        q.pop();
        for (long neigh : adj[curr]){
            if (!visited[neigh]){
                visited[neigh] = true;
                q.push(neigh);
            }
        }
    }
}

long disc_count(vector< vector<long> >& adj) {
    long counter = 0;
    vector<bool> visited(adj.size(), false);
    for (unsigned long i=0; i<adj.size(); i++){
        if (!visited[i]){
            bfs(adj, i, visited);
            counter++;
        }
    }
    return counter;
}

int main() {
    long n, m;
    scanf("%ld %ld", &n, &m);
    
    // getting adjacency list from the input
    vector< vector<long> > adj(n);
    while (m-- > 0){
        cin >> ws;
        long x, y;
        scanf("%ld %ld", &x, &y);
        adj[x].push_back(y);
        adj[y].push_back(x);
    }

    long n_party = disc_count(adj);

    cout << n_party;
    
    return 0;
}