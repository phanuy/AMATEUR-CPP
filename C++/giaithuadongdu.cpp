#include <iostream>

using namespace std;

int main(){
	int n; cin >> n;
	long long mod = 1000000007;
	long long gt = 1;
	for (int i = 1; i<=n; i++){
		gt*=i%mod;
		cout << gt%mod << endl;
	}
}
