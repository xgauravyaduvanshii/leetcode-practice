// LeetCode 4072. Maximum Alternating Subarray Sum With One Deletion — Medium
// https://leetcode.com/problems/maximum-alternating-subarray-sum-with-one-deletion/
// Submission 2209444125 — Accepted, C++
//
// My thinking: same idea as the Python version — four states track
// the best alternating sum of a subarray ending at the current
// element: a/b end with a +/- term and use no deletion, c/d the same
// with the one deletion used. Starting fresh gives x for a and c;
// extending flips the sign (b from a, d from c); deleting the current
// element carries a into c and b into d unchanged. The answer is the
// best of the four states over all positions.
class Solution {
public:
    long long maxAlternatingSum(vector<int>& nums) {
        const long long NEG = (long long)-4e18;
        long long a = NEG, b = NEG, c = NEG, d = NEG, ans = NEG;
        for (int x : nums) {
            long long na = max((long long)x, b == NEG ? NEG : b + x);
            long long nb = a == NEG ? NEG : a - x;
            long long nc = max({(long long)x, d == NEG ? NEG : d + x, a});
            long long nd = max(b, c == NEG ? NEG : c - x);
            a = na; b = nb; c = nc; d = nd;
            ans = max({ans, a, b, c, d});
        }
        return ans;
    }
};
