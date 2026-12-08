#include <bits/stdc++.h>
using namespace std;
 
int main() {
    int t;
    cin >> t;
    while(t--){
        int n;
        cin >> n;
        int ans=0;
        int i=2;
        while (i<2*n){
            cout <<"? " << i+1<<" " << i+2 << endl ;
            int inp;
            cin >> inp;
            if (inp==1){
                ans=i+2;
                break;
            }
            i+=2;
            
        }
        if (ans==0){
            cout << "? "<< 1<<" " << 3<<endl;
            int inp1;
            cin >> inp1;
            cout << "? "<< 1<<" " << 4<<endl;
            int inp2;
            cin >> inp2;
            if (inp1+inp2>=1){
                ans=1;
            }else{
                ans=2;
            }
            
        }
        cout << "! "<< ans<<endl;
    }
	return 0;
 
}