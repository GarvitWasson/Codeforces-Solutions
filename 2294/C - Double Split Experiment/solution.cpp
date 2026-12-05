#include <bits/stdc++.h>
using namespace std;
 
void solve() {
    int n;
    cin >> n;
 
    vector<long long> s(n + 1, 0);
 
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        s[i] = s[i - 1] + x;
    }
 
    long long T = s[n];
 
    unordered_map<long long, int> freq;
 
    for (int j = 2; j < n; j++) {
        freq[s[j]]++;
    }
 
    long long ans = 0;
 
    for (int i = 1; i < n - 1; i++) {
        long long num = s[i] * (T + 1);
        long long den = s[i] + 1;
 
        if (den == 0) {
            if (T == -1) {
                ans += (n - i - 1);
            }
        }
        else if (num % den == 0) {
            long long required = num / den;
 
            if (freq.count(required)) {
                ans += freq[required];
            }
        }
 
        freq[s[i + 1]]--;
 
        if (freq[s[i + 1]] == 0) {
            freq.erase(s[i + 1]);
        }
    }
 
    cout << ans << '
';
}
 
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
 
    int t;
    cin >> t;
 
    while (t--) {
        solve();
    }
 
    return 0;
}