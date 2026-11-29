// LeetCode 2925. Maximum Score After Applying Operations on a Tree — Medium
// https://leetcode.com/problems/maximum-score-after-applying-operations-on-a-tree/
// Submission 2206028521 — Accepted, C++
//
// My thinking: same idea as the Python version — root the tree at
// 0, work bottom-up, and for each node keep the subtree sum and
// the best score. A leaf scores 0; any other node takes the better
// of its own value plus the children's best scores, or the
// children's whole subtree sums.
class Solution {
public:
    long long maximumScoreAfterOperations(vector<vector<int>>& edges, vector<int>& values) {
        int n = values.size();
        vector<vector<int>> graph(n);
        for (auto& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        vector<int> parent(n, -1);
        vector<int> order;
        order.reserve(n);
        order.push_back(0);
        parent[0] = -2;
        for (int i = 0; i < (int)order.size(); i++) {
            int u = order[i];
            for (int v : graph[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    order.push_back(v);
                }
            }
        }
        vector<long long> dp(n, 0), sub(n, 0);
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            long long total = values[u];
            long long dpSum = 0, subSum = 0;
            bool isLeaf = true;
            for (int v : graph[u]) {
                if (v == parent[u]) continue;
                isLeaf = false;
                dpSum += dp[v];
                subSum += sub[v];
            }
            total += subSum;
            sub[u] = total;
            dp[u] = isLeaf ? 0 : max((long long)values[u] + dpSum, subSum);
        }
        return dp[0];
    }
};
