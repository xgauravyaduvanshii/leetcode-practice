// LeetCode 3644. Maximum K to Sort a Permutation — Medium
// https://leetcode.com/problems/maximum-k-to-sort-a-permutation/
// Submission 2208013068 — Accepted, C++ (824/824)
//
// My thinking: same idea as the Python version — a swap with
// value k is only allowed between two positions whose values
// AND to exactly k, so both values must contain every bit of
// k. Every misplaced element has to move by such swaps, so k
// must be a submask of every misplaced element, and the largest
// such value is the bitwise AND of all the misplaced values.
// If nothing is misplaced the permutation is already sorted
// and the answer is 0. The -1 sentinel is safe because all
// values are non-negative. O(n) time, O(1) extra space.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int sortPermutation(vector<int>& nums) {
        int ans = -1;
        for (int i = 0; i < (int)nums.size(); i++) {
            if (nums[i] != i) {
                ans = (ans == -1) ? nums[i] : (ans & nums[i]);
            }
        }
        return ans == -1 ? 0 : ans;
    }
};
