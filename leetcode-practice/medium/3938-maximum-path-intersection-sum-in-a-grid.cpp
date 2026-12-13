// LeetCode 3938. Maximum Path Intersection Sum in a Grid — Medium
// https://leetcode.com/problems/maximum-path-intersection-sum-in-a-grid/
// Submission 2208914104 — Accepted, C++ (582/582 testcases)
//
// My thinking: same idea as the Python version — the two paths can
// only meet in one row or one column. If two shared cells sat in
// different rows, player 1 (who only moves right or down) would
// need their columns in one order while player 2 (who only moves
// right or up) would need them in the opposite order, which forces
// both cells into the same column; the same argument the other way
// round forces any two shared cells in different columns into the
// same row. So the shared cells always form one contiguous stretch
// of a single row or column. A lone shared cell is possible only
// strictly inside the grid: on any border, whichever way a player
// enters or leaves that cell, the neighbouring cell on that side is
// on the other player's route too. Every such row or column stretch
// of length at least two is achievable, and so is every interior
// cell on its own, so the answer is the best length-at-least-two
// subarray sum over all rows and columns — a small change to
// Kadane's algorithm that keeps only subarrays of length two or
// more — or the best strictly interior cell, whichever is larger.
#include <algorithm>
#include <vector>

using namespace std;

class Solution {
public:
    int maxScore(vector<vector<int>>& grid) {
        int m = grid.size();
        int n = grid[0].size();
        // Largest subarray sum using at least two elements.
        auto bestSegment = [](const vector<int>& a) {
            int best = a[0] + a[1];
            int cur = a[0] + a[1];
            for (size_t i = 2; i < a.size(); i++) {
                cur = max(a[i - 1] + a[i], cur + a[i]);
                best = max(best, cur);
            }
            return best;
        };
        int ans = bestSegment(grid[0]);
        for (int i = 1; i < m; i++) ans = max(ans, bestSegment(grid[i]));
        vector<int> column(m);
        for (int j = 0; j < n; j++) {
            for (int i = 0; i < m; i++) column[i] = grid[i][j];
            ans = max(ans, bestSegment(column));
        }
        for (int i = 1; i < m - 1; i++) {
            for (int j = 1; j < n - 1; j++) {
                ans = max(ans, grid[i][j]);
            }
        }
        return ans;
    }
};
