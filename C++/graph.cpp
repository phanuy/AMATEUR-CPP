#include <iostream>
#include <vector>
#include <cstring>

using namespace std;

int n, m;
vector<int> adj[1001];
bool visited[1001];

void inp() {
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int x, y; 
        cin >> x >> y;
        adj[x].push_back(y);
        adj[y].push_back(x);
    }
    memset(visited, false, sizeof(visited)); // Kh?i t?o l?i m?ng visited
}

bool dfs(int u, int par) {
    visited[u] = true;
    for (int v : adj[u]) {
        if (!visited[v]) {
            if (dfs(v, u)) return true; // Ki?m tra chu trình t? d?nh chua tham
        } else if (v != par) {
            return true; // N?u g?p l?i d?nh dã tham mà không ph?i cha
        }
    }
    return false;
}

int main() {
	inp();
	if (dfs(4,2)) cout << 1;
}

