// LeetCode 3153. Sum of Digit Differences of All Pairs — Medium
// https://leetcode.com/problems/sum-of-digit-differences-of-all-pairs/
// Submission 2206741871 — Accepted, C++
//
// My thinking: same idea as the Python version — scan the numbers
// left to right, keeping per position how many times each digit
// appeared; a new digit d at a position differs from all earlier
// numbers except the ones that showed d there.

class Solution {
public:
    long long sumDigitDifferences(vector<int>& nums) {
        long long ans = 0;
        int m = to_string(nums[0]).size();
        vector<vector<long long>> counts(m, vector<long long>(10, 0));
        for (int i = 0; i < (int)nums.size(); i++) {
            string t = to_string(nums[i]);
            for (int j = 0; j < m; j++) {
                int d = t[j] - '0';
                ans += i - counts[j][d];
                counts[j][d]++;
            }
        }
        return ans;
    }
};
