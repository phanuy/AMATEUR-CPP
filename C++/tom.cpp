#include<bits/stdc++.h>

using namespace std;

int gian[1000];
int n, m;
vector<int> adj[1001];
bool visited[1001];
int demgian;
int ca=0;
vector<int> rs;
void inp(){
	cin >> n >> m;
	for (int i = 0; i < n; i++){
		cin >> gian[i];
	}
	for (int i = 0; i < n-1; i++){
		int x, y; cin >> x >> y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	memset(visited,false,sizeof(visited));
}
void dfs(int u){
	cout << u << " ";
	visited[u] = true;
	if(gian[u] == 1){
		demgian++;
	}
	if (demgian <= m) ca++;
	if (demgian == m){
		--demgian;
		return;
	}
	for (int x : adj[u]){
		if (!visited[x]){;
			dfs(x);
		}
	}
}
int main(){
	inp();
	dfs(1);
	cout << demgian;
}



