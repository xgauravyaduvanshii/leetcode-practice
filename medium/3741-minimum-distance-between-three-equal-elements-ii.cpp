// LeetCode 3741. Minimum Distance Between Three Equal Elements II — Medium
// https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/
// Submission 2208283799 — Accepted, C++ (979/979)
//
// My thinking: for a fixed value, any three of its
// positions i < j < k give distance 2 * (k - i), so
// the cheapest triple for that value is three
// consecutive occurrences. I record every position
// per value as I scan, and each time a value has
// three or more positions I check the last three —
// that is the best triple ending here — keeping the
// smallest distance over all values. No value with
// three positions means the answer is -1.
class Solution {
public:
    int minimumDistance(vector<int>& nums) {
        unordered_map<int, vector<int>> pos;
        int ans = INT_MAX;
        for (int i = 0; i < (int)nums.size(); i++) {
            auto& v = pos[nums[i]];
            v.push_back(i);
            if ((int)v.size() >= 3) {
                ans = min(ans, 2 * (v.back() - v[v.size() - 3]));
            }
        }
        return ans == INT_MAX ? -1 : ans;
    }
};
