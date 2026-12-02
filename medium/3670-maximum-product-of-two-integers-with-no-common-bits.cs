// LeetCode 3670. Maximum Product of Two Integers With No Common Bits — Medium
// https://leetcode.com/problems/maximum-product-of-two-integers-with-no-common-bits/
// Submission 2208072196 — Accepted, C# (763/763)
//
// My thinking: same idea as the Python version — two values
// are disjoint exactly when one is a submask of the other's
// bitwise complement, so for every mask I want the largest
// input value that is a submask of it. That is a classic SOS
// (sum over subsets) DP: start with dp[mask] = mask itself
// when mask is one of the values (0 otherwise), then for each
// bit fold dp[mask] into dp[mask | (1 << bit)] with plain
// loops. The table only needs to be as wide as the largest
// value's bit length (at most 20 bits, since nums[i] <= 1e6).
// Duplicate values can never pair with each other (a value
// shares all its own bits), so I deduplicate first; and if
// the AND of all values is nonzero, every value shares that
// bit and no pair exists at all, so the answer is 0 at once.
// For each value x, dp[full ^ x] is the largest value
// disjoint from x, and the best product over all x is the
// answer. O(B * 2^B) time with B = bit length of the max
// value, O(2^B) extra space.
public class Solution {
    public long MaxProduct(int[] nums) {
        Array.Sort(nums);
        int[] values = new int[nums.Length];
        int count = 0;
        for (int i = 0; i < nums.Length; i++) {
            if (i == 0 || nums[i] != nums[i - 1]) {
                values[count++] = nums[i];
            }
        }
        if (count < 2) {
            return 0;
        }
        int allAnd = values[0];
        for (int i = 1; i < count; i++) {
            allAnd &= values[i];
        }
        if (allAnd != 0) {
            return 0;
        }
        int width = 0;
        while ((1 << width) <= values[count - 1]) {
            width++;
        }
        int size = 1 << width;
        int[] dp = new int[size];
        for (int i = 0; i < count; i++) {
            dp[values[i]] = values[i];
        }
        for (int bit = 0; bit < width; bit++) {
            int step = 1 << bit;
            for (int mask = 0; mask < size; mask++) {
                if ((mask & step) != 0 && dp[mask ^ step] > dp[mask]) {
                    dp[mask] = dp[mask ^ step];
                }
            }
        }
        int full = size - 1;
        long best = 0;
        for (int i = 0; i < count; i++) {
            int partner = dp[full ^ values[i]];
            if (partner != 0) {
                long product = (long)values[i] * partner;
                if (product > best) {
                    best = product;
                }
            }
        }
        return best;
    }
}
