// LeetCode 3932. Count K-th Roots in a Range — Medium
// https://leetcode.com/problems/count-k-th-roots-in-a-range/
// Submission 2208908789 — Accepted, C# (1002/1002 testcases)
//
// My thinking: same idea as the Python version — the perfect k-th
// powers up to n are 0^k, 1^k, 2^k, ... up to the largest x with
// x^k <= n, so there are that largest x plus one of them (counting
// 0). I find that largest x by binary search, multiplying in a
// long with an early stop as soon as the running product passes n
// so no overflow is ever possible. The answer for [l, r] is then
// count(r) minus count(l - 1). When k is 1 every integer is a
// first power, so count(n) is just n + 1 and no search is needed.
public class Solution {
    public int CountKthRoots(int l, int r, int k) {
        return Count(r, k) - Count(l - 1, k);
    }

    // Number of x >= 0 with x^k <= n.
    private int Count(int n, int k) {
        if (n < 0) return 0;
        if (k == 1) return n + 1;
        int lo = 0, hi = 1000000;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (PowerFits(mid, k, n)) lo = mid;
            else hi = mid - 1;
        }
        return lo + 1;
    }

    private bool PowerFits(int x, int k, int n) {
        long result = 1;
        for (int i = 0; i < k; i++) {
            result *= x;
            if (result > n) return false;
        }
        return true;
    }
}
