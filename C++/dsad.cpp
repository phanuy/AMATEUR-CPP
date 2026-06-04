#include<bits/stdc++.h>

using namespace std;

int n, k, a[100], isfinal = 0;
void ktao(){
	for (int i = 1; i <= k; i++){
		a[i] = i;
	}
}

void sinh(){
	int i = k;
	while (i>=1 && a[i]==n-k+i){
		--i;
	}
	if (i == 0){
		isfinal = 1;
	}
	else{
		a[i]++;
		for (int j = i + 1; j <=k; j++){
			a[j] = a[j-1]+1;
		}
	}
}
int main(){
	int n, k; cin >> n >> k;
	ktao();
	while(!isfinal){
		for (int i = 1; i<=k; i++){
			cout << a[i];
		}
		cout << endl;
		sinh();
	}
}
