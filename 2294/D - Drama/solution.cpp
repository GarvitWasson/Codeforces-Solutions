#include <bits/stdc++.h>
using namespace std;
 
int main() {
    int t;
    scanf("%d", &t);
    while (t--) {
        int n;
        scanf("%d", &n);
        vector<int> freq(128, 0);
        int T = 0;
        for (int i = 0; i < n; i++) {
            int x;
            scanf("%d", &x);
            freq[x]++;
            T |= x;
        }
        if (T == 0) {
            printf("0
");
            continue;
        }
        int best = n;
        for (int b = 0; b < 7; b++) {
            if (!((T >> b) & 1)) continue;
            int k = 0, O = 0;
            for (int v = 0; v < 128; v++) {
                if (freq[v] && ((v >> b) & 1)) {
                    k += freq[v];
                    O |= v;
                }
            }
            int need = ((T >> (b + 1)) << (b + 1)) & ~O;
            const int INF = 1e9;
            vector<int> dp(128, INF);
            dp[0] = 0;
            for (int v = 0; v < 128; v++) {
                if (!freq[v] || ((v >> b) & 1)) continue;
                for (int m = 0; m < 128; m++) {
                    if (dp[m] < INF) {
                        dp[m | v] = min(dp[m | v], dp[m] + 1);
                    }
                }
            }
            int extra = INF;
            for (int m = 0; m < 128; m++) {
                if ((m & need) == need) extra = min(extra, dp[m]);
            }
            if (extra < INF) best = min(best, k + extra);
        }
        int envy = n - best;
        printf("%d
", envy);
    }
    return 0;
}