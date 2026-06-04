#include<bits/stdc++.h>

using namespace std;

int check(int n){
	int s = -1;
	for (int i = 2; i<=sqrt(n); i++){
		while (n%i==0){
			s=i;
			n/=i;
		}
	}
	if (n!=1) s=n;
	return s;
}
int main(){
	int t; cin >> t;
	for (int i =1; i<=t; i++){
		int n; cin >> n;
		cout << check(n);
	}
}
