#include <iostream>
#include <math.h>
using namespace std;

int main(){
	int a,b,c;
	cin >> a >> b >> c;
	long long rs = 1ll*a*(b+c)+1ll*b*(a+c);
	cout << rs;
