#include <iostream>

using namespace std;

int main(){
	int a,b;
	cin >> a >> b;
	swap(a,b);
	long long rs = (long long)a*128 + 97* (long long)b + 1000;
	cout << rs;
}
