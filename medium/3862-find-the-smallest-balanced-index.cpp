// LeetCode 3862. Find the Smallest Balanced Index — Medium
// https://leetcode.com/problems/find-the-smallest-balanced-index/
// Submission 2208794064 — Accepted, C++ (915/915)
//
// My thinking: an index is balanced when the sum to its left equals the
// product to its right, with an empty left sum of 0 and an empty right
// product of 1. I precompute suffix products from the right, capping
// them at 10^15 — safely above the largest possible left sum
// (10^5 * 10^9 = 10^14), so a capped product can never falsely match
// a left sum. Then I scan left to right with a running sum and return
// the first index where the running sum equals the suffix product.

class Solution {
public:
    int smallestBalancedIndex(vector<int>& nums) {
        const long long CAP = 1000000000000000LL;
        int n = nums.size();
        vector<long long> suffix(n + 1, 1);
        for (int i = n - 1; i >= 0; --i) {
            // Cap before multiplying so the product cannot overflow.
            if (suffix[i + 1] > CAP / nums[i]) {
                suffix[i] = CAP;
            } else {
                suffix[i] = suffix[i + 1] * nums[i];
            }
        }
        long long leftSum = 0;
        for (int i = 0; i < n; ++i) {
            if (leftSum == suffix[i + 1]) {
                return i;
            }
            leftSum += nums[i];
        }
        return -1;
    }
};
