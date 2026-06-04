#include <iostream>
#include <algorithm>
#include <cmath>
using namespace std;

int main(){
	long long n,u1,d; cin >> n >> u1 >> d;
	long long ans = n*(2*u1+(n-1)*d)/2;
	cout << ans;
}
