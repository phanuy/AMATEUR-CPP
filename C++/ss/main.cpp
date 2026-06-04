#include <bits/stdc++.h>

using namespace std;
char a[1000][1000];
bool check1(int n, int m, string s){
    for (int i = 0; i < m; i++){
        bool ok = true;
         for (int j = 0; j < n; j++){
            if (a[j][i] != s[j]){
                ok = false;
            }
         }
        if (ok) return true;
    }
    return false;
}
bool check2(int n, int m, string s){
    for (int i = 0; i < n; i++){
        bool ok = true;
         for (int j = 0; j < m; j++){
            if (a[i][j]!=s[j]){
                ok = false;
            }
         }
        if (ok) return true;
    }
    return false;
}
int main()
{
    int n, m;
    cin >> n >> m;
    cin.ignore();
    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            cin >> a[i][j];
        }
    }
    string s; cin >> s;
    if (check1(n,m,s) || check2(n,m,s)) cout << "YES";
    else cout << "NO";

}
