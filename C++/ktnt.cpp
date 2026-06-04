#include<bits/stdc++.h>

using namespace std;

bool nt(int n){
    for (int i = 2; i<=sqrt(n); i++){
    	if (n%i==0) return false;
	}
	return n>1;
}
bool csnt(int n){
	int sum = 0;
    while (n!=0){
    	int r = n%10;
    	if (r!=2 && r!=3 && r!=5 && r!=7) return false;
    	sum += r;
	}
	return nt(sum);
}
int main(){
    int a, b; cin >> a >> b;
    int dem = 0;
    for(int i = a; i <= b; i++){
        if(csnt(i) && nt(i)){
            ++dem;
        }
    }
    cout << dem << endl;
}


