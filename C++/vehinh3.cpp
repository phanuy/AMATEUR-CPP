#include <iostream>

using namespace std;

int main(){
	int n; cin >> n;
	int d=1;
	for (int i = 1; i<=n; i++){
		for (int j=1; j<=n;j++){
			cout << d << " ";
			d++;
		}
		cout << endl;
	}
	cout << endl;
	for (int i = 1; i<=n; i++){
		int dem = i;
		for (int j = 1; j<=n; j++){
			cout << dem << " ";
			dem++;
		}
		cout << endl;
	}
	cout << endl;
	for (int i = 1; i<=n; i++){
		for (int j=1; j<=n-i;j++){
			cout << "~";
		}
		for (int j = 1; j<=i; j++){
			cout << i;
		}
		cout << endl;
	}
	cout << endl;
	int s = 4;
	for (int i =1; i<=n; i++){
		int kc = i;
		for (int j =1; j<=i; j++){
			cout << kc << " ";
			kc+=s;
			s--;
		}
		cout << endl;
	}
}
