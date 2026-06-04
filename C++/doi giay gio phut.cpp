#include <iostream>

using namespace std;

int main(){
	long long n;
	cin >> n;
	long long gio = n/3600;
	n=n%3600;
	long long phut = n/60;
	n=n%60;
	cout << gio << "h : " << phut << "m : " << n << "s" << endl;
	cout << 27%28;
}
