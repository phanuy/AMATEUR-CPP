#include <iostream>
#include <math.h>
#include <iomanip>
using namespace std;

int main(){
	int x,y;
	cin >> x >> y;
	long long rs = sqrt(pow(x,2)+pow(y,2));
	cout << fixed << setprecision(2) << rs;
}
