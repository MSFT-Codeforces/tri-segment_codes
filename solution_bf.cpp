#include <iostream>
#include <string>
#include <vector>

using namespace std;

static const long long MOD = 998244353LL;

static int digitSumInRange(const string &s, int l, int r) {
    // Sum digits in s[l..r-1]
    int sum = 0;
    for (int i = l; i < r; i++) {
        sum += (s[i] - '0');
    }
    return sum;
}

static int mod7OfSubstring(const string &s, int l, int len) {
    // Compute value of s[l..l+len-1] modulo 7 (leading zeros allowed)
    int value = 0;
    for (int i = 0; i < len; i++) {
        value = (value * 10 + (s[l + i] - '0')) % 7;
    }
    return value;
}

static bool isMissionStable(const string &a, const string &b, const string &c) {
    string s = a + b + c;
    int totalLen = (int)s.size();
    if (totalLen % 3 != 0) {
        return false;
    }

    int m = totalLen / 3;
    int sum1 = digitSumInRange(s, 0, m);
    int sum2 = digitSumInRange(s, m, 2 * m);
    int sum3 = digitSumInRange(s, 2 * m, 3 * m);

    if (!(sum1 == sum2 && sum2 == sum3)) {
        return false;
    }

    int midMod7 = mod7OfSubstring(s, m, m);
    return (midMod7 == 0);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<string> tiles(n);
    for (int i = 0; i < n; i++) {
        cin >> tiles[i];
    }

    long long answer = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            for (int k = 0; k < n; k++) {
                if (isMissionStable(tiles[i], tiles[j], tiles[k])) {
                    answer++;
                    if (answer >= MOD) {
                        answer -= MOD;
                    }
                }
            }
        }
    }

    cout << (answer % MOD) << "\n";
    return 0;
}