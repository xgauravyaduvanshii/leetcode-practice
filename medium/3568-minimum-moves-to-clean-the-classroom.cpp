// LeetCode 3568. Minimum Moves to Clean the Classroom — Medium
// https://leetcode.com/problems/minimum-moves-to-clean-the-classroom/
// Submission 2207822788 — Accepted, C++ (799/799)
//
// My thinking: same idea as the Python version — BFS over (row,
// column, litter-mask, energy). Moving costs 1 energy, landing
// on 'R' refills it to full, and landing on 'L' sets that litter
// bit. BFS pops states in increasing move order, so the first
// state popped with every litter bit set is the minimum number
// of moves. I prune with the best energy ever seen at each (row,
// column, mask): a state holding no more energy than an earlier
// visit to the same spot with the same mask can never do better,
// so it is dropped. A state with 0 energy left is stuck unless
// it is standing on 'R' — but arriving on 'R' already refilled
// it, so 0 energy always means stuck.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minMoves(vector<string>& classroom, int energy) {
        int m = (int)classroom.size();
        int n = (int)classroom[0].size();
        vector<vector<int>> litterId(m, vector<int>(n, -1));
        int sr = -1, sc = -1, litterCount = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (classroom[r][c] == 'L') {
                    litterId[r][c] = litterCount++;
                } else if (classroom[r][c] == 'S') {
                    sr = r;
                    sc = c;
                }
            }
        }
        int full = (1 << litterCount) - 1;
        if (full == 0) {
            return 0;
        }
        // best[r][c][mask] = most energy ever held at that spot with that mask.
        vector<vector<vector<int>>> best(
            m, vector<vector<int>>(n, vector<int>(1 << litterCount, -1)));
        struct State {
            int r, c, mask, left, moves;
        };
        queue<State> q;
        q.push({sr, sc, 0, energy, 0});
        best[sr][sc][0] = energy;
        const int dr[4] = {1, -1, 0, 0};
        const int dc[4] = {0, 0, 1, -1};
        while (!q.empty()) {
            State cur = q.front();
            q.pop();
            if (cur.mask == full) {
                return cur.moves;
            }
            if (cur.left == 0) {
                continue;
            }
            for (int d = 0; d < 4; d++) {
                int nr = cur.r + dr[d];
                int nc = cur.c + dc[d];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) {
                    continue;
                }
                char cell = classroom[nr][nc];
                if (cell == 'X') {
                    continue;
                }
                int nmask = cur.mask;
                if (cell == 'L') {
                    nmask |= 1 << litterId[nr][nc];
                }
                int nleft = (cell == 'R') ? energy : cur.left - 1;
                if (nleft <= best[nr][nc][nmask]) {
                    continue;
                }
                best[nr][nc][nmask] = nleft;
                q.push({nr, nc, nmask, nleft, cur.moves + 1});
            }
        }
        return -1;
    }
};
