#include<bits/stdc++.h>

using namespace std;

int n, m;

vector<int> adj[1001];
vector<int> r_adj[1001];
stack<int> st;
bool visited[1001];
void inp(){
	cin >> n >> m;
	for (int i = 0; i < m; i++){
		int x, y; cin >> x >> y;
		adj[x].push_back(y);
		r_adj[y].push_back(x);
	}
	memset(visited, false, sizeof(visited));
}
void dfs(int u){
	visited[u] = true;
	for (int x : adj[u]){
		if (!visited[x]){
			dfs(x);
		}
	}
	st.push(u);
}

void dfs2(int u){
	cout << u << " ";
	visited[u] = true;
	for (int x : r_adj[u]){
		if (!visited[x]){
			dfs2(x);
		}
	}
}
void ssc(){
	for (int i = 1; i <=n; i++){
		if (!visited[i]){
			dfs(i);
		}
	}
	int cnt = 0;
	memset(visited,false,sizeof(visited));
	while(!st.empty()){
		int v = st.top(); st.pop();
		if (!visited[v]){
			dfs2(v);
			cnt++;
		}
	}
	if (cnt == 1) cout << 1;
	else cout << 0;
}
int main(){
	inp();
	ssc();
}
