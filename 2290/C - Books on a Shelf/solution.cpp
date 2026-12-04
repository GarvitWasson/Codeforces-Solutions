#include <bits/stdc++.h>
using namespace std;
 
int main() {
    int t;
    cin >> t;
 
    while (t--) {
        int n;
        cin >> n;
 
        vector<int> L(n);
        for (int i = 0; i < n; i++) {
            cin >> L[i];
        }
 
        map<int, int> d;
        int c = 0;
 
        for (int i : L) {
            if (d.find(i) == d.end()) {
                d[i] = 1;
            } else {
                d[i]++;
            }
        }
 
        for (auto i : d) {
            if (i.second == 1) {
                c--;
            }
            c += 2;
        }
 
        cout << endl;
        cout << c << endl;
 
        vector<int> neww;
        for (auto i : d) {
            neww.push_back(i.first);
        }
 
        for (int i : neww) {
            cout << i << " ";
        }
 
        for (int j = neww.size() - 1; j >= 0; j--) {
            int i = neww[j];
            for (int k = 0; k < d[i] - 1; k++) {
                cout << i << " ";
            }
        }
    }
 
    return 0;
}