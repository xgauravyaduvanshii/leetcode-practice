// LeetCode 3341. Find Minimum Time to Reach Last Room I — Medium
// https://leetcode.com/problems/find-minimum-time-to-reach-last-room-i/
// Submission 2207127659 — Accepted, C++
//
// My thinking: same idea as the Python version — entering a neighbour
// costs one second plus any wait until it opens, so the earliest entry
// time is the later of my current time and that room's opening time,
// plus one, and Dijkstra's algorithm over the grid finds the earliest
// arrival at the last room. The infinity here must be far above
// 1,000,000,000: a room's opening time can itself be 1,000,000,000, so
// a real arrival time can be 1,000,000,001, which an INF of exactly
// 1,000,000,000 would wrongly refuse to record. (That was the earlier
// wrong-answer submission 2207126667; this file is the fixed one.)

class Solution {
public:
    int minTimeToReach(vector<vector<int>>& moveTime) {
        int n = moveTime.size();
        int m = moveTime[0].size();
        const long long INF = (long long)4e18;
        vector<vector<long long>> dist(n, vector<long long>(m, INF));
        dist[0][0] = 0;
        using State = tuple<long long, int, int>;
        priority_queue<State, vector<State>, greater<State>> pq;
        pq.emplace(0, 0, 0);
        const int dirs[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!pq.empty()) {
            auto [d, i, j] = pq.top();
            pq.pop();
            if (d != dist[i][j]) continue;
            if (i == n - 1 && j == m - 1) return (int)d;
            for (auto& dir : dirs) {
                int ni = i + dir[0];
                int nj = j + dir[1];
                if (ni < 0 || ni >= n || nj < 0 || nj >= m) continue;
                long long nd = max(d, (long long)moveTime[ni][nj]) + 1;
                if (nd < dist[ni][nj]) {
                    dist[ni][nj] = nd;
                    pq.emplace(nd, ni, nj);
                }
            }
        }
        return (int)dist[n - 1][m - 1];
    }
};
