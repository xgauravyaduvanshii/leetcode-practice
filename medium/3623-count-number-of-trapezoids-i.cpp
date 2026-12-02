// LeetCode 3623. Count Number of Trapezoids I — Medium
// https://leetcode.com/problems/count-number-of-trapezoids-i/
// Submission 2207981924 — Accepted, C++ (555/555)
//
// My thinking: same idea as the Python version — a horizontal
// trapezoid needs two points on one horizontal line and two on
// another, so I group the points by their y-coordinate. A level
// with c points contributes C(c, 2) pairs, and any pair from one
// level combined with any pair from a different level gives one
// trapezoid. Summing over unordered pairs of levels: if S is the
// sum of the per-level pair counts and Q the sum of their
// squares, the answer is (S^2 - Q) / 2. Everything is done
// modulo 1,000,000,007, using the modular inverse of 2 for the
// halving. Counts stay in long long so no intermediate overflows.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countTrapezoids(vector<vector<int>>& points) {
        const long long MOD = 1000000007LL;
        unordered_map<int, long long> byY;
        for (const auto& p : points) byY[p[1]]++;
        long long totalPairs = 0, sumSq = 0;
        for (const auto& kv : byY) {
            long long c = kv.second;
            long long pairs = (c * (c - 1) / 2) % MOD;
            totalPairs = (totalPairs + pairs) % MOD;
            sumSq = (sumSq + pairs * pairs) % MOD;
        }
        long long ans = (totalPairs * totalPairs - sumSq) % MOD;
        if (ans < 0) ans += MOD;
        ans = ans * 500000004LL % MOD; // inverse of 2 mod 1e9+7
        return (int)ans;
    }
};
