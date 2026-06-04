#include<bits/stdc++.h>

using namespace std;

int n, m;
char a[1001][1001];
int dx[4]={1,0,-1,0};
int dy[4]={0,1,0,-1};

bool visited[1001][1001];

void bfs(pair<int,int> u){
	queue<pair<int,int>> q;
	q.push(u);
	int area = 1;
	visited[u.first][u.second] = true;
	while(!q.empty()){
		pair<int,int> v = q.front(); q.pop();
		int current1 = v.first;
		int current2 = v.second;
		for (int i = 0; i < 4; i++){
			int x1 = current1+dx[i];
			int x2 = current2+dy[i];
			if (x1 < n && x1 >=0 && x2 < m && x2>=0 && a[x1][x2] == '.' && !visited[x1][x2]){
				visited[x1][x2] = true;
				area++;
				q.push({x1,x2});
			}
		}
	}
	cout << area << " ";
}
int main(){
	cin >> n >> m;
	for (int i = 0; i < n; i++){
		for (int j = 0; j < m; j++){
			cin >> a[i][j];
		}
	}
	for (int i = 0; i < n; i++){
		for (int j = 0; j < m; j++){
			if (!visited[i][j] && a[i][j] == '.'){
				bfs({i,j});
			}
		}
	}
}

