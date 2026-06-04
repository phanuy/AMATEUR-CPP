#include <iostream>

using namespace std;

int main(){
	int x,y,z;
	cin >> x >> y >> z;
	int rs1 = x%10;
	int rs2 = y%100;
	int rs3 = z%1000;
	int final_results = rs1 + rs2 + rs3;
	cout << final_results;
}
