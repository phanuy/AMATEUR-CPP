#include <iostream>
#include <algorithm>
#include <cmath>
using namespace std;

int main(){
	int k2,k3,k5,k6;
	cin >> k2 >> k3 >> k5 >> k6;
	int k256 = min({k2,k5,6});
	int k32 = min({k2-k256,3});
	cout << k32*32 + k256*256;
}
