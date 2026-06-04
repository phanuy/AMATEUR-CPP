#include <iostream>
#include <iomanip>
using namespace std;

int main(){
	int h,m,k;
	cin >> h >> m >> k;
	int phut = h*28+m+k;
	double test = phut*1.0/28*1.0;
	cout << test << endl;
	int gio = phut/28;
	gio = gio % 28;
	phut%=28;
	cout << setfill('0') << setw(2) << gio << "h:"  << setfill('0') << setw(2) << phut << "m";
}
