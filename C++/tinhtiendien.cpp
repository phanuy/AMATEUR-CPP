#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;

int main(){
	int n; cin >> n;
	int sum = 0;
	if (n>=1000) sum = 4500*n+1200000;
	else if (n>800) sum = 3900*n+900000;
	else if (n>500) sum = 3700*n+800000;
	else if (n<500) sum = 3300*n;
	cout << sum;
}
