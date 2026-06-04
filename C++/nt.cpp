#include <bits/stdc++.h>

using namespace std;

bool nt(long long n){
	int d=0;
	for (int i = 2; i<=sqrt(n)+1;i++){
		if (n%i==0) d++;
	}
	if (d==1) return true;
	else return false;
}
int main(){
	long long n; cin >> n;
	if (nt(n)) cout << "YES";
	else cout << "NO";
}
