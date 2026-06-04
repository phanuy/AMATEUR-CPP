#include <iostream>

using namespace std;

int main(){
	long long n;
	int a,b;
	cin >> n >> a >> b;
	if (a*2<b) cout << n/a;
	else if (a*2>b){
		if (n%2==0) cout << n/b;
		else if (n%2!=0) cout << (n/2)*b+a;
	}
}
