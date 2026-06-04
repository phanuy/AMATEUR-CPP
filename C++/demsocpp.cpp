#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;

int main(){
	int n; cin >> n;
	int dem = 0;
	int sum=0;
	for (int i = 0; i<n; i++){
		char kitu;
		cin >> kitu;
		if (isdigit(kitu)){
			sum+=kitu-'0';
		}
		else if (isalpha(kitu)){
			dem++;
		}
	}
	cout << dem << endl;
	cout << sum;
}
