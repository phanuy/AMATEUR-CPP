#include <iostream>

using namespace std;

int main(){
	int a,b,c,n;
	cin >> a >> b >> c >> n;
	int s = a + b + c + n;
	if (s%3==0){
		if (s>=a && s>=b && s>=c) cout << "YES";
		else cout << "NO";
	}
	cout << "NO";
}
