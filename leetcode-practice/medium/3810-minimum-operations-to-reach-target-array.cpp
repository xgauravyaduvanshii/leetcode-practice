// LeetCode 3810. Minimum Operations to Reach Target Array — Medium
// https://leetcode.com/problems/minimum-operations-to-reach-target-array/
// Submission 2208569255 — Accepted, C++ (1014/1014)
//
// My thinking: one operation picks a value x and fixes every maximal
// run of x at once, so each distinct wrong value needs its own
// operation — but one operation handles all of that value's runs
// together. Positions already equal to the target need nothing. So the
// answer is simply how many distinct values appear at positions where
// nums and target differ.
class Solution {
public:
    int minOperations(vector<int>& nums, vector<int>& target) {
        unordered_set<int> seen;
        for (int i = 0; i < (int)nums.size(); i++) {
            if (nums[i] != target[i]) seen.insert(nums[i]);
        }
        return (int)seen.size();
    }
};
