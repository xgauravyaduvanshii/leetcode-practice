// LeetCode 2966. Divide Array Into Arrays With Max Difference — Medium
// https://leetcode.com/problems/divide-array-into-arrays-with-max-difference/
// Submission 2206234958 — Accepted, C++
//
// My thinking: same idea as the Python version — sort once, then
// cut the array into consecutive triples. Inside a triple the
// smallest and largest are the ends, so the triple is valid exactly
// when last minus first is at most k; if any triple fails, no
// grouping can work and I return an empty list.
class Solution {
public:
    vector<vector<int>> divideArray(vector<int>& nums, int k) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> ans;
        for (int i = 0; i < (int)nums.size(); i += 3) {
            if (nums[i + 2] - nums[i] > k) return {};
            ans.push_back({nums[i], nums[i + 1], nums[i + 2]});
        }
        return ans;
    }
};
