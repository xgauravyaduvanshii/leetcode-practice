// LeetCode 2930. Number of Strings Which Can Be Rearranged to Contain Substring — Medium
// https://leetcode.com/problems/number-of-strings-which-can-be-rearranged-to-contain-substring/
// Submission 2206033414 — Accepted, Go
//
// My thinking: same idea as the Python version — a string works
// exactly when it has at least one 'l', at least two 'e's, and at
// least one 't'. Inclusion-exclusion over the three missing
// requirements, all modulo 1e9+7.
func stringCount(n int) int {
    const MOD = 1000000007
    modPow := func(a, e int) int {
        r := 1
        for e > 0 {
            if e&1 == 1 {
                r = r * a % MOD
            }
            a = a * a % MOD
            e >>= 1
        }
        return r
    }
    ans := modPow(26, n)
    ans = (ans - 3*modPow(25, n)%MOD + MOD) % MOD
    ans = (ans - n%MOD*modPow(25, n-1)%MOD + MOD) % MOD
    ans = (ans + 3*modPow(24, n)) % MOD
    ans = (ans + 2*n%MOD*modPow(24, n-1)) % MOD
    ans = (ans - modPow(23, n) + MOD) % MOD
    ans = (ans - n%MOD*modPow(23, n-1)%MOD + MOD) % MOD
    return ans
}
