#include <iostream>
#include <iomanip>

using namespace std;

int main(){
	int a,b;
	cin >> a >> b;
	int rs = a+b;
	int rs1 = a-b;
	long long rs2 = 1ll*a*b;
	cout << rs << endl;
	cout << rs1 << endl;
	cout << rs2 << endl;
	if (b==0) cout << "INVAILD";
	else{
		double rs3 = 1.0*a/b;
		cout << fixed << setprecision(4) << rs3;
	}
}
