#include <iostream>

using namespace std;

int main(){
	int n;
	cin >> n;
	if (n==365) cout << 1 << " " << 0 << " " << 0;
	else if (n>365){
		cout << n/365 << " ";
		int rs1 = n-365;
		cout << rs1/7 << " ";
		cout << rs1-((rs1/7)*7);
}
	
}
