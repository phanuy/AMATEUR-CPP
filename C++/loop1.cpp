#include <bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int thuong=0;
	int hoa=0;
	int chuso=0;
	int dacbiet=0;
	for (int i = 0; i<n; i++){
		char c; cin >> c;
		if (isdigit(c)) chuso++;
		else if (isupper(c)) hoa++;
		else if (islower(c)) thuong++;
		else dacbiet++; 
	}
	cout << thuong << " " << hoa << " " << chuso << " " << dacbiet;
}
