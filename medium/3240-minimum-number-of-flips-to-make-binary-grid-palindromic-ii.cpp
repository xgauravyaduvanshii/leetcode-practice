// LeetCode 3240. Minimum Number of Flips to Make Binary Grid Palindromic II — Medium
// https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-ii/
// Submission 2206947401 — Accepted, C++
//
// My thinking: same idea as the Python version — each group of
// four mirrored cells must be all equal, and groups of four never
// break the divisible-by-4 rule. Only the middle-row and
// middle-column pairs matter for parity, and the centre cell must
// be 0; if the pairs made 1 are odd in number, flip the cheapest
// one to fix the parity.

class Solution {
public:
    int minFlips(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        int ans = 0;
        for (int i = 0; i < m / 2; i++) {
            for (int j = 0; j < n / 2; j++) {
                int ones = grid[i][j] + grid[i][n - 1 - j] + grid[m - 1 - i][j] + grid[m - 1 - i][n - 1 - j];
                ans += min(ones, 4 - ones);
            }
        }
        vector<int> diffs;
        if (m % 2 == 1) {
            int i = m / 2;
            for (int j = 0; j < n / 2; j++) {
                int s = grid[i][j] + grid[i][n - 1 - j];
                ans += min(s, 2 - s);
                diffs.push_back((2 - s) - s);
            }
        }
        if (n % 2 == 1) {
            int j = n / 2;
            for (int i = 0; i < m / 2; i++) {
                int s = grid[i][j] + grid[m - 1 - i][j];
                ans += min(s, 2 - s);
                diffs.push_back((2 - s) - s);
            }
        }
        if (m % 2 == 1 && n % 2 == 1) ans += grid[m / 2][n / 2];
        int onesPairs = 0;
        for (int d : diffs) if (d < 0) onesPairs++;
        if (onesPairs % 2 == 1) {
            int best = INT_MAX;
            for (int d : diffs) best = min(best, abs(d));
            ans += best;
        }
        return ans;
    }
};
