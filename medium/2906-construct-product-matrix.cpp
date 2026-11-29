// LeetCode 2906. Construct Product Matrix — Medium
// https://leetcode.com/problems/construct-product-matrix/
// Submission 2206002046 — Accepted, C++
//
// My thinking: same idea as the Python version — flatten the grid
// and build prefix and suffix products modulo 12345, since
// division is not available. The answer for a cell is
// prefix[k] * suffix[k + 1].
class Solution {
public:
    vector<vector<int>> constructProductMatrix(vector<vector<int>>& grid) {
        const int MOD = 12345;
        int n = grid.size();
        int m = grid[0].size();
        int N = n * m;
        vector<int> flat(N);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                flat[i * m + j] = grid[i][j] % MOD;
            }
        }
        vector<int> prefix(N + 1, 1), suffix(N + 1, 1);
        for (int i = 0; i < N; i++) {
            prefix[i + 1] = (int)((long long)prefix[i] * flat[i] % MOD);
        }
        for (int i = N - 1; i >= 0; i--) {
            suffix[i] = (int)((long long)suffix[i + 1] * flat[i] % MOD);
        }
        vector<vector<int>> ans(n, vector<int>(m));
        for (int k = 0; k < N; k++) {
            ans[k / m][k % m] = (int)((long long)prefix[k] * suffix[k + 1] % MOD);
        }
        return ans;
    }
};
