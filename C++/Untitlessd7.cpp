#include <bits/stdc++.h>
using namespace std;

using ll = long long;

int main(){
	long long n; cin >> n;
	if(n == 0){
		cout << "28tech\n";
		return 0;
	}
	int c = 0, l = 0;
	n = abs(n);
	while(n){
		cout << n;
		if(n % 2 == 1){
			++l;
		}
		else{
			++c;
		}
		n /= 10; // n = n / 10
	}
	if(l < c) 
		cout << "28tech\n";
	else
		cout << "29tech\n";
}
