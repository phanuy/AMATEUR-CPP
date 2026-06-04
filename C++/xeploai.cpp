#include <iostream>

using namespace std;

int main(){
	double a,b,c,d;
	cin >> a >> b >> c >> d;
	double rs = ((a+b)+(c*2)+(d*3))/4;
	cout << rs;
	if (rs>=8) cout << "GIOI";
	else if (rs<8 && rs>=6.5) cout << "KHA";
	else if (rs<6.5 && rs>=5) cout << "TRUNG BINH";
	else if (rs<5) cout << "YEU";
	
}
