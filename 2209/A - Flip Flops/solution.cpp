#include <bits/stdc++.h>
using namespace std;
 
int main() {
    int t;
    cin >> t;
    while (t--){
        long long n, c, k;
        cin >>n>>c>>k;
        vector<int>L(n);
        for (int i=0; i<n; i++){
            cin >> L[i];
        }
        sort(L.begin(), L.end());
        for (auto it:L){
            if (it>c){
                break;
            }
            int r=min(k, c-it);
            k-=r;
            c+=it+r;
            
        }
        cout << c<<endl;
    }
	return 0;
 
}