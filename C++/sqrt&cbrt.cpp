#include <iostream>
#include <math.h>
#include <iomanip>
using namespace std;

int main(){
	int n;
	cin >> n;
	float cb2 = sqrt(n);
	float cb3 = cbrt(n);
	cout << fixed << setprecision(2) << cb2 << endl;
	cout << fixed << setprecision(3) << cb3 << endl;
}
