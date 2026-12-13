// LeetCode 4031. Find All Numbers Disappeared in an Array II — Medium
// https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array-ii/
// Submission 2209301297 — Accepted, C++
//
// My thinking: same idea as the Python version — record the
// numbers from nums in a hash set, then sweep lower..upper once,
// grouping consecutive missing integers into [start, end] ranges
// and closing each range at the first present integer after it.
class Solution {
public:
    vector<vector<int>> findDisappearedNumbers(vector<int>& nums, int lower, int upper) {
        unordered_set<int> present(nums.begin(), nums.end());
        vector<vector<int>> res;
        int start = -1;
        for (int x = lower; x <= upper; x++) {
            if (!present.count(x)) {
                if (start == -1) start = x;
            } else if (start != -1) {
                res.push_back({start, x - 1});
                start = -1;
            }
        }
        if (start != -1) res.push_back({start, upper});
        return res;
    }
};
