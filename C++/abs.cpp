#include<bits/stdc++.h>

using namespace std;

int nt(int a){
	for (int i = 2; i<=sqrt(a); i++){
		if (a%i==0) return false;
	}
	return true;
}
int cnt(int n){
	int d = 0;
	while (n){
		if (n%10 == 2 || n%10 ==3 || n%10 == 5 || n%10 == 7) d++;
		n/=10;
	}
	return d;
}
bool cmp(int a, int b){
	int c1 = cnt(a), c2 = cnt(b);
	return c1 > c2;
}
int main(){
	int n; cin >> n;
	int a[n];
	for (int i = 0; i < n; i++){
		cin >> a[i];
	}
	stable_sort(a,a+n,cmp);
	for (auto x:a) cout << x << " ";
}


