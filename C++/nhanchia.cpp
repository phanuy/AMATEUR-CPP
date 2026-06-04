#include <iostream>
#include <iomanip>
using namespace std;

int main(){
	int n;
	cin >> n;
	long long rs1 = (long long)n*2;
	long long rs2 = (long long)n*10;
	int rs3 = n/2;
	double rs4 = 1.0*n/2;
	cout << rs1 << endl << rs2 << endl << rs3 << endl << fixed << setprecision(3) << rs4;
	
}
