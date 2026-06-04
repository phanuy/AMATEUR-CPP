#include <iostream>

using namespace std;

int main(){
	long long n; cin >> n;
	int rs1 = n%100;
	int rs2 = rs1%10;
	int rs3 = rs1/10;
	if (rs2%2==0 && rs3%2==0 || (rs2%2!=0 && rs3%2!=0)){
		cout << "28tech";
	} 
	else{
		cout << "29tech";
	}
}
