#include <bits/stdc++.h>
using namespace std;
 
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
 
    int t;
    cin >> t;
 
    while (t--) {
        int n;
        cin >> n;
 
        vector<long long> x(n), y(n);
 
        for (int i = 0; i < n; i++) cin >> x[i];
        for (int i = 0; i < n; i++) cin >> y[i];
 
        long long A = 0, B = 0;
 
        for (int i = n - 1; i >= 0; i--) {
            long long newA = max(x[i] - y[i] + A, B);
            long long newB = min(y[i] - x[i] + B, A);
 
            A = newA;
            B = newB;
        }
 
        if (A > 0) cout << "Sunny
";
        else if (A < 0) cout << "Aubrey
";
        else cout << "Draw
";
    }
}