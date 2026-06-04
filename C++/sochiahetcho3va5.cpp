#include <iostream>

using namespace std;

int main(){
	long long n;
	cin >> n;
	long long rs1 = n/3;
	long long rs2 = n/5;
	long long rs3 = n/15;
	cout << rs1+rs2-rs3;
}
