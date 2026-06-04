#include <iostream>
#include <math.h>
#include <iomanip>
using namespace std;

int main(){
	int r;
	cin >> r;
	float pi = 3.14;
	double rs = 2*pi*r;
	double rs1= pi*pow(r,2);
	cout << fixed << setprecision(4) << rs << ' ' << fixed << setprecision(4) << rs1;
}
