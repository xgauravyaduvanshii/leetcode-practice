// LeetCode 3133. Minimum Array End — Medium
// https://leetcode.com/problems/minimum-array-end/
// Submission 2206722658 — Accepted, C++
//
// My thinking: same idea as the Python version — the answer keeps
// every 1-bit of x, and the bits of n - 1 are written into x's
// zero positions, lowest first. All arithmetic is long long: the
// first version shifted a 32-bit int past bit 31 and crashed.
// (First C++ submission 2206721937 was a Runtime Error for exactly
// that reason; this is the fixed, accepted version.)

class Solution {
public:
    long long minEnd(int n, int x) {
        long long ans = x;
        long long m = n - 1;
        int pos = 0;
        while (m > 0) {
            if ((((long long)x >> pos) & 1LL) == 0) {
                if (m & 1LL) {
                    ans |= (1LL << pos);
                }
                m >>= 1;
            }
            pos++;
        }
        return ans;
    }
};
