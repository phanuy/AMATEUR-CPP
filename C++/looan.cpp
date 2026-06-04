#include <bits/stdc++.h>
using namespace std;

using ll = long long;

int n, m, a[505][505];
int s, t, u, v;

int dx[8] = {-2, -1, -2, -1, 2,1,2,1};
int dy[8] = {-1, -2, 1, 2,-1,-2,1,2};

void nhap(){
    cin >> n >> m;
    cin >> s >> t >> u >> v;
    --s; --t; --u; --v;
    for(int i = 0; i < n; i++){
        for(int j = 0; j < m; j++){
            cin >> a[i][j];
        }
    }
}

void loang(int i, int j){
    a[i][j] = 0;
    for(int k = 0; k < 4; k++){
        int i1 = i + dx[k], j1 = j + dy[k];
        if(i1 >= 0 && i1 < n && j1 >= 0 && j1 < m && a[i1][j1] == 1){
            loang(i1, j1);
        }
    }
}

int main(){
    nhap();
    loang(s, t);
    if(a[u][v] == 0){
        cout << "YES\n";
    }
    else{
        cout << "NO\n";
    }
}
