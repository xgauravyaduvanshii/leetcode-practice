// LeetCode 3659. Partition Array Into K-Distinct Groups — Medium
// https://leetcode.com/problems/partition-array-into-k-distinct-groups/
// Submission 2208046623 — Accepted, C++ (953/953)
//
// My thinking: same idea as the Python version — there must be
// exactly n/k groups of size k, so if n is not divisible by k
// the answer is false at once. Each group holds distinct
// elements, so any single value can appear at most once per
// group — at most n/k times overall. That frequency bound is
// also sufficient: with g = n/k groups, put the copies of each
// value into distinct groups round-robin (value v's copies go
// to groups 0, 1, ..., freq(v) - 1, and different values
// interleave without clashing because no value exceeds g
// copies), which fills every group with k distinct elements.
// So I count frequencies and return false if any value appears
// more than n/k times, true otherwise. O(n) time, O(n) extra
// space for the counts.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool partitionArray(vector<int>& nums, int k) {
        int n = (int)nums.size();
        if (n % k != 0) {
            return false;
        }
        int groups = n / k;
        unordered_map<int, int> freq;
        for (int x : nums) {
            if (++freq[x] > groups) {
                return false;
            }
        }
        return true;
    }
};
