#include<bits/stdc++.h>

using namespace std;
int a[1005][1005];
int main(){
    int n,m,q; cin >> n >> m >> q;
    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            cin >> a[i][j];
        }
    }
    while (q--){
        int x, y, z; cin >> x >> y >> z;
        y--;
        z--;
        if (x == 1){
            for (int j = 0; j < m; j++){
                swap(a[y][j],a[z][j]);
            }
        }
        else{
            for (int i = 0; i < n; i++){
                swap(a[i][y],a[i][z]);
        }
        }
    }
    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            cout << a[i][j] << " ";
        }
        cout << endl;
    }
}
