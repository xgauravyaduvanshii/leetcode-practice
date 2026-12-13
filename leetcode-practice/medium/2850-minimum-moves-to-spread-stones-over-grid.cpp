// LeetCode 2850. Minimum Moves to Spread Stones Over Grid — Medium
// https://leetcode.com/problems/minimum-moves-to-spread-stones-over-grid/
// Submission 2205359067 — Accepted, C++
//
// My thinking: same idea as the Python version — collect
// the extra stones and the empty cells, then try every
// pairing (at most 8!) and keep the cheapest total
// Manhattan distance.
class Solution {
public:
    int minimumMoves(vector<vector<int>>& grid) {
        vector<pair<int, int>> extras, zeros;
        for (int r = 0; r < 3; r++)
            for (int c = 0; c < 3; c++) {
                if (grid[r][c] > 1)
                    for (int t = 0; t < grid[r][c] - 1; t++)
                        extras.push_back({r, c});
                else if (grid[r][c] == 0)
                    zeros.push_back({r, c});
            }
        int best = INT_MAX;
        sort(zeros.begin(), zeros.end());
        do {
            int cost = 0;
            for (size_t i = 0; i < extras.size(); i++)
                cost += abs(extras[i].first - zeros[i].first)
                      + abs(extras[i].second - zeros[i].second);
            best = min(best, cost);
        } while (next_permutation(zeros.begin(), zeros.end()));
        return best;
    }
};
