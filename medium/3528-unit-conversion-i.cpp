// LeetCode 3528. Unit Conversion I — Medium
// https://leetcode.com/problems/unit-conversion-i/
// Submission 2207678805 — Accepted, C++ (744/744)
//
// My thinking: same idea as the Python version — the n - 1 conversions
// form a tree, and unit 0 reaches every other unit through exactly one
// chain of conversions, so just walk outward from unit 0. Build a
// directed adjacency list (source -> target with its factor) and do a
// stack-based traversal: a unit's answer is its parent's answer times
// the factor on the edge into it, all taken modulo 1_000_000_007.
// Unit 0 itself is 1. Products use long long so the multiplication
// cannot overflow before the modulo.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> baseUnitConversions(vector<vector<int>>& conversions) {
        const long long MOD = 1000000007LL;
        int n = (int)conversions.size() + 1;
        vector<vector<pair<int, int>>> graph(n);
        for (auto& c : conversions) {
            graph[c[0]].push_back({c[1], c[2]});
        }
        vector<long long> ans(n, 0);
        ans[0] = 1;
        vector<int> stack = {0};
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            for (auto [v, f] : graph[u]) {
                ans[v] = ans[u] * f % MOD;
                stack.push_back(v);
            }
        }
        vector<int> out(n);
        for (int i = 0; i < n; i++) out[i] = (int)ans[i];
        return out;
    }
};
