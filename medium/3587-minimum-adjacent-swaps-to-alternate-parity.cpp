// LeetCode 3587. Minimum Adjacent Swaps to Alternate Parity — Medium
// https://leetcode.com/problems/minimum-adjacent-swaps-to-alternate-parity/
// Submission 2207843330 — Accepted, C++ (976/976)
//
// My thinking: same idea as the Python version — the counts of
// evens and odds can differ by at most 1, otherwise the answer
// is -1. There are only two patterns: evens on the even indices,
// or odds on the even indices, and a pattern is feasible exactly
// when that parity's count equals (n + 1) / 2. For a feasible
// pattern, matching its numbers to the target even indices in
// order is cheapest, and each adjacent swap moves one number by
// one position, so the cost is the sum of |current index -
// target index| over the matched pairs. I take the smaller cost
// over the feasible patterns; the sums run in long long so no
// intermediate overflows.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minSwaps(vector<int>& nums) {
        int n = (int)nums.size();
        vector<int> evens, odds;
        for (int i = 0; i < n; i++) {
            if (nums[i] % 2 == 0) evens.push_back(i);
            else odds.push_back(i);
        }
        if (abs((int)evens.size() - (int)odds.size()) > 1) return -1;

        auto cost = [](const vector<int>& positions) {
            // Match the k-th number of this parity to the k-th even
            // index (0, 2, 4, ...); adjacent swaps add up exactly.
            long long c = 0;
            for (int t = 0; t < (int)positions.size(); t++) {
                c += llabs((long long)positions[t] - 2LL * t);
            }
            return c;
        };

        int evenSlots = (n + 1) / 2;
        long long ans = -1;
        if ((int)evens.size() == evenSlots) ans = cost(evens);
        if ((int)odds.size() == evenSlots) {
            long long c = cost(odds);
            if (ans == -1 || c < ans) ans = c;
        }
        return (int)ans;
    }
};
