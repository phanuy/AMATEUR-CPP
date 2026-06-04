#include<bits/stdc++.h>
typedef long long ll;
using namespace std;
ll lcm(int a, int b){
	return a/__gcd(a,b)*b;
}
int main(){
	ll a,b; cin >> a >> b;
	cout << __gcd(a,b) << " " << lcm(a,b);
}
