// LeetCode 3067. Count Pairs of Connectable Servers in a Weighted Tree Network — Medium
// https://leetcode.com/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/
// Submission 2206407574 — Accepted, C++
//
// My thinking: same idea as the Python version — for each server c,
// count per branch how many servers sit at a distance from c that
// is divisible by signalSpeed, then combine the branches pairwise:
// (total^2 - sum of squares) / 2.
class Solution {
public:
    vector<int> countPairsOfConnectableServers(vector<vector<int>>& edges, int signalSpeed) {
        int n = (int)edges.size() + 1;
        vector<vector<pair<int, int>>> g(n);
        for (auto& e : edges) {
            g[e[0]].push_back({e[1], e[2]});
            g[e[1]].push_back({e[0], e[2]});
        }
        function<int(int, int, long long)> dfs = [&](int u, int parent, long long dist) -> int {
            int cnt = (dist % signalSpeed == 0) ? 1 : 0;
            for (auto [v, w] : g[u]) {
                if (v == parent) continue;
                cnt += dfs(v, u, dist + w);
            }
            return cnt;
        };
        vector<int> ans(n, 0);
        for (int c = 0; c < n; c++) {
            long long total = 0, sq = 0;
            for (auto [v, w] : g[c]) {
                int cnt = dfs(v, c, w);
                total += cnt;
                sq += 1LL * cnt * cnt;
            }
            ans[c] = (int)((total * total - sq) / 2);
        }
        return ans;
    }
};
