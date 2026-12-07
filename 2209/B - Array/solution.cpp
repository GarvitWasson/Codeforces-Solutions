#include <bits/stdc++.h>
using namespace std;
 
int main() {
    int t;
    cin >> t;
    while (t--){
        int n;
        cin >> n;
        vector<int> L(n), ans(n);
        for (int i=0;i<n;i++){
            cin >> L[i];
            
        }
        
        for (int i=0; i<n;i++){
            int j=i+1;
            int a=0, b=0;
            while (j<n){
                if (L[j]>L[i]){
                    a+=1;
                }else if(L[i]>L[j]){
                    b+=1;
                }
                j++;
            }
            ans[i]=max(a,b);
        }
        for (auto it:ans){
            cout << it<<" ";
        }
        cout << endl;
    }
	return 0;
 
}