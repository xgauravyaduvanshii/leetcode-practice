// LeetCode 3759. Count Elements With at Least K Greater Values — Medium
// https://leetcode.com/problems/count-elements-with-at-least-k-greater-values/
// Submission 2208413882 — Accepted, C++ (927/927)
//
// My thinking: an element has at least k greater elements
// exactly when it is strictly below the k-th largest value,
// because the k largest values are all greater than anything
// below them and nothing else is. So I sort once, read off
// that threshold, and count how many elements sit below it;
// k = 0 qualifies everything since zero greater elements are
// always available.
class Solution {
public:
    int countElements(vector<int>& nums, int k) {
        if (k == 0) {
            return (int)nums.size();
        }
        vector<int> sortedNums = nums;
        sort(sortedNums.begin(), sortedNums.end());
        int threshold = sortedNums[sortedNums.size() - k];
        int answer = 0;
        for (int x : nums) {
            if (x < threshold) {
                answer++;
            }
        }
        return answer;
    }
};
