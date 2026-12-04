// LeetCode 4094. Count Frequency Staircase Subarrays I — Medium
// https://leetcode.com/problems/count-frequency-staircase-subarrays-i/
// Submission 2209476043 — Accepted, C++
//
// My thinking: same idea as the Python version — for each left end I
// extend right, tracking each distinct value's first-appearance rank
// and its running frequency, plus a mismatch count of values whose
// frequency is not yet their rank. A new distinct value starts with
// frequency 1 against rank = its order; growing a frequency toward
// its rank fixes a mismatch, growing past it creates one, and growing
// past the rank can never be repaired by extending further, so I
// break. Whenever the mismatch count is 0, the subarray is a
// staircase.
class Solution {
public:
    int countStaircase(vector<int>& nums) {
        int n = nums.size();
        long long ans = 0;
        for (int left = 0; left < n; ++left) {
            unordered_map<int, int> freq, rank;
            int mismatch = 0, distinct = 0;
            for (int right = left; right < n; ++right) {
                int v = nums[right];
                auto it = rank.find(v);
                if (it == rank.end()) {
                    ++distinct;
                    rank[v] = distinct;
                    freq[v] = 1;
                    if (distinct != 1) ++mismatch;
                } else {
                    int rk = it->second;
                    int f = freq[v];
                    if (f == rk) ++mismatch;
                    else if (f + 1 == rk) --mismatch;
                    freq[v] = f + 1;
                    if (freq[v] > rk) break;
                }
                if (mismatch == 0) ++ans;
            }
        }
        return (int)ans;
    }
};
