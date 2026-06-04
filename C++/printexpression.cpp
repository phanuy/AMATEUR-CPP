#include <iostream>

using namespace std;

int main()
{
	int x,y,z,t;
	cin >> x >> y >> z >> t;
	cout << y << ',' << z << ',' << x << ',' << t << endl;
	long long tong = (long long)x + y + z +t;
	long long tich = x - y + 1ll*z * t; 
	cout << tong << endl;
	cout << tich;
		
}
