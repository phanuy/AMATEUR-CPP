#include <iostream>
#include <math.h>

using namespace std;

int main(){
	double x;
	cin >> x;
	int rs1 = ceil(x);
	int rs2 = floor(x);
	int rs3 = round(x);
	cout << rs2 <<endl;
	cout << rs1 << endl;
	cout << rs3;
}
