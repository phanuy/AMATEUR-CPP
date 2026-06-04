#include <iostream>

using namespace std;

int main(){
	int a,b; cin >> a >> b;
	long long mod = 1000000007;
	long long t = 1;
	for (int i = 1; i<=b; i++){
		t*=a;
		t%=mod;
	}
	cout << t;
}
