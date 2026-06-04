#include <iostream>

using namespace std;

int main(){
	int n,m,a;
	cin >> n >> m >> a;
	int rs1 = (n-a+1)/a;
	int rs2 = (m-a+1)/a;
	cout << rs1*rs2;
	
}
