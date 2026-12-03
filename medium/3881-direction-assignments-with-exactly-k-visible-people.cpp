// LeetCode 3881. Direction Assignments with Exactly K Visible People — Medium
// https://leetcode.com/problems/direction-assignments-with-exactly-k-visible-people/
// Submission 2208861952 — Accepted, C++ (999/999)
//
// My thinking: same idea as the Python version — a person left
// of pos is visible exactly when they face left, and a person
// right of pos exactly when they face right, so with L people
// on the left and R on the right I choose i visible on the left
// and k - i on the right in C(L, i) * C(R, k - i) ways, summed
// over every feasible i, and doubled because the person at pos
// faces either way freely. Binomial coefficients come from
// factorials and modular inverse factorials modulo 10^9+7.
// O(n) time and space.
const int MOD = 1000000007;

long long modPow(long long a, long long e) {
    long long r = 1;
    while (e > 0) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}

class Solution {
public:
    int countVisiblePeople(int n, int pos, int k) {
        int left = pos;
        int right = n - 1 - pos;

        vector<long long> fact(n + 1, 1), invFact(n + 1, 1);
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
        invFact[n] = modPow(fact[n], MOD - 2);
        for (int i = n; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        auto comb = [&](int a, int b) -> long long {
            if (b < 0 || b > a) return 0;
            return fact[a] * invFact[b] % MOD * invFact[a - b] % MOD;
        };

        long long ways = 0;
        for (int i = max(0, k - right); i <= min(left, k); i++) {
            ways = (ways + comb(left, i) * comb(right, k - i)) % MOD;
        }
        return (int)(ways * 2 % MOD);
    }
};
