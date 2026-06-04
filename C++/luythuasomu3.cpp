#include<bits/stdc++.h>
typedef long long ll;
using namespace std;

bool nt(int n){
    if (n < 2) return false;
    for (int i = 2; i <= sqrt(n); i++){
        if (n % i == 0){
            return false;
        }
    }
    return true;
}
bool nghichdao(int n){
	int m = n;
	int nghich=0;
	while (n){
	    nghich = nghich * 10 + n % 10;
	    n /= 10;
	}
	return m==nghich;
}
bool check(int n){
    int s = 0, nghich = 0, m = n;
    while (n){
        s += n % 10;
        n /= 10;
    }
    return nt(m) && nghichdao(s);
}

int main(){
    int a, b; cin >> a >> b;
    for (int i = a; i <= b; i++){
        if (check(i)){
            cout << i << " ";
        }
    }
}
