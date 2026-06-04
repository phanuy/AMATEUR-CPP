#include <bits/stdc++.h>

using namespace std;
int a[1000][1000];
//bool check1(int n, int m, string s){
//    for (int i = 0; i < m; i++){
//        string c = "";
//         for (int j = 0; j < n; j++){
//            for (int k = 0; k < s.size(); k++){
//                c+=a[j][i];
//            }
//            if (c.find(s)!=string::npos) return true;
//         }
//    }
//    return false;
//}
//bool check2(int n, int m, string s){
//    for (int i = 0; i < n; i++){
//        string c ="";
//         for (int j = 0; j < m; j++){
//            for (int k = 0; k < s.size(); k++){
//                c+=a[i][j];
//            }
//            if (c.find(s)!=string::npos) return true;
//         }
//    }
//    return false;
int main()
{
    int n;
    cin >> n;
    for (int i = 0; i < n; i++){
        for (int j = 0; j < n; j++){
            cin >> a[i][j];
        }
    }
    for (int i = 0; i < n; i++){
        for (int j = n-1; j>=0; j--){
            cout << a[j][i] << " ";
        }
        cout << endl;
    }
//    string s; cin >> s;
//    if (check1(n,m,s) || check2(n,m,s)) cout << "YES";
//    else cout << "NO";

}
