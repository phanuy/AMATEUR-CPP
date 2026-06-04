#include <bits/stdc++.h>
using namespace std;
long long sum(long long a){
	int s=0;
	while (a!=0){
		s+=a%10;
		a/=10;
	}
	return s;
	
}
int main(){
	long long a; cin >> a;
	cout << sum(a);
}
