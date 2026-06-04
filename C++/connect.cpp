#include<bits/stdc++.h>

using namespace std;

int n, m;

vector<int> adj[1001];

int degree[1001];

int color[1001];

void inp(){
	cin >> n >> m;
	for (int i = 0; i < m; i++){
		int x, y; cin >> x >> y;
		adj[x].push_back(y);
		degree[y]++;
	}
	memset(color, 0, sizeof(color));
}

bool connect(int u){
	queue<int> q;
	if (degree[u] == 0){
		q.push(u);
	}
	int cnt = 0;
	while (!q.empty()){
		int v = q.front();
		cnt++;
		q.pop();
		for (int x : adj[v]){
			degree[x]--;
			if (degree[x] == 0){
				q.push(x);
			}
		}
	}
	return cnt == n;
}
int main(){
	inp();
	for (int i = 1; i <=n ;i++){
		if (color[i] == 0){
			if (connect(i)) {
				cout << 1;
				return 0;
			}
		}
	}
	cout << 0;
}
