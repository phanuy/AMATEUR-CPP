#include <bits/stdc++.h>

using namespace std;
char a[1000][1000];

int main()
{
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            cin >> a[i][j];
        }
    }
    cout << '\n';
   for (int i = 0; i < m; i++){
        for (int j = 0; j < n; j++){
            cout << a[j][i];
        }
        cout << endl;
   }
}

