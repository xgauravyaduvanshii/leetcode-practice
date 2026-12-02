// LeetCode 3551. Minimum Swaps to Sort by Digit Sum — Medium
// https://leetcode.com/problems/minimum-swaps-to-sort-by-digit-sum/
// Submission 2207705538 — Accepted, C++ (807/807)
//
// My thinking: same idea as the Python version — sorting is by
// digit sum first and by the number itself on ties, and the
// numbers are distinct, so the target order is fully fixed. The
// minimum number of swaps to reach it is a cycle count: each
// element belongs at one known position, and a cycle of length L
// can be fixed in L - 1 swaps. I build the value-to-target-
// position map, walk each unvisited cycle, and add length - 1
// for every cycle.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minSwaps(vector<int>& nums) {
        auto digitSum = [](int x) {
            int s = 0;
            while (x > 0) {
                s += x % 10;
                x /= 10;
            }
            return s;
        };
        int n = (int)nums.size();
        vector<int> ordered = nums;
        sort(ordered.begin(), ordered.end(), [&](int a, int b) {
            int da = digitSum(a), db = digitSum(b);
            return da != db ? da < db : a < b;
        });
        unordered_map<int, int> pos;
        for (int i = 0; i < n; i++) {
            pos[ordered[i]] = i;
        }
        vector<char> seen(n, 0);
        int swaps = 0;
        for (int i = 0; i < n; i++) {
            if (seen[i] || pos[nums[i]] == i) {
                continue;
            }
            int j = i, length = 0;
            while (!seen[j]) {
                seen[j] = 1;
                j = pos[nums[j]];
                length++;
            }
            swaps += length - 1;
        }
        return swaps;
    }
};
