#include <iostream>
#include <iomanip>
using namespace std;

int main(){
	int b,a;
	cin >> b >> a;
	float rs = 1.0*a/b;
	cout <<a/b <<endl;
	cout << fixed << setprecision(2) << rs;
}
