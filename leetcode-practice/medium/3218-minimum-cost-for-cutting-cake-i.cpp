// LeetCode 3218. Minimum Cost for Cutting Cake I — Medium
// https://leetcode.com/problems/minimum-cost-for-cutting-cake-i/
// Submission 2206772682 — Accepted, C++
//
// My thinking: same idea as the Python version — sort all cuts
// by descending cost and make the expensive ones first while
// the piece count in the other direction is small; long long
// guards the running total.

class Solution {
public:
    int minimumCost(int m, int n, vector<int>& horizontalCut, vector<int>& verticalCut) {
        vector<pair<int, int>> cuts;
        for (int c : horizontalCut) cuts.emplace_back(c, 0);
        for (int c : verticalCut) cuts.emplace_back(c, 1);
        sort(cuts.begin(), cuts.end(), greater<>());
        long long total = 0;
        int hPieces = 1, vPieces = 1;
        for (auto [cost, kind] : cuts) {
            if (kind == 0) {
                total += 1LL * cost * vPieces;
                hPieces++;
            } else {
                total += 1LL * cost * hPieces;
                vPieces++;
            }
        }
        return (int)total;
    }
};
