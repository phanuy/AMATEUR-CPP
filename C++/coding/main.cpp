#include<bits/stdc++.h>

using namespace std;

int main(){
    int n,m,x,y; cin >> n>>m>>x>>y;
    int a[n+5][m+5];
    int b[x+5][y+5];
    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            cin >> a[i][j];
        }
    }
    for (int i = 0; i < x; i++){
        for (int j = 0; j < y; j++){
            cin >> b[i][j];
        }
    }
    bool found = false;
    for (int i = 0; i <= n-x; i++){
        for (int j = 0; j <= m-y; j++){
            bool ok = true;
            for (int p = 0; p<x; p++){
                for (int k = 0; k<y; k++){
                    if (a[i+p][j+k]!=b[p][k]){
                        ok = false;
                    }
                }
            }
            if (ok == true){
                found = true;
                break;
            }
        }
    }
    if (found) cout << "YES";
    else cout << "NO";
}
