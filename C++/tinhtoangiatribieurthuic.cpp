#include <iostream>
#include <math.h>
using namespace std;

int main(){
	int x;
	cin >> x;
	long long rs = (1ll*pow(x,3)+(1ll*3*(pow(x,2)))+x+1);
	cout << rs;
}
