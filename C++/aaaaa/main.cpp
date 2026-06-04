#include<bits/stdc++.h>
#define int long long
int a[1005][1005];
int b[1005][1005];
using namespace std;
main(){
    int n, m, x, y; cin >> n >> m >> x >> y;
    for (int i = 0; i < n; i++){
        for (int j = 0; j<m; j++){
            cin >> a[i][j];
        }
    }
    for (int i = 0; i < x; i++){
        for (int j = 0; j < y; j++){
            cin >> b[i][j];
        }
    }
    int i_x =0, i_y = 0;
    int cnt = 0;
    for (int i = 0;i < n; i++){
        for (int j = 0; j < m; j++){
            if (a[i][j] == b[i_x++][i_y++] && i_x < x && i_x < y){
                cnt++;
                cout << b[1][1] << " ";
                i_x = 0;
                i_y = 0;
            }
        }
    }
    cout << cnt;
    if (cnt == x*y) cout << "YES";
    else cout << "NO";
}
