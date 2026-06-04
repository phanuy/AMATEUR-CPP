#include <bits/stdc++.h>

using namespace std;

int main(){
	long long a,b; cin >> a >> b;
	long long rs = min(a,b);
	long long s = 1;
	for (int i = 1; i<=rs; i++){
		s*=i;
	}
	cout << s;
}
