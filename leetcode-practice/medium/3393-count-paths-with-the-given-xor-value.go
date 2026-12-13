// LeetCode 3393. Count Paths With the Given XOR Value — Medium
// https://leetcode.com/problems/count-paths-with-the-given-xor-value/
// Submission 2207288139 — Accepted, Go
//
// My thinking: I walk the grid once, keeping for each cell how many ways
// reach it with each possible xor value (0..15, since every cell value and
// k are below 16). A cell's xor x can only come from the cell above or the
// cell to the left with xor x ^ value, so I add those two counts mod
// 1e9+7. Only two rows of 16-wide tables are needed, because a cell only
// looks up and left. The answer is the count for the bottom-right cell
// with xor exactly k.

func countPathsWithXorValue(grid [][]int, k int) int {
    const MOD = 1000000007
    m, n := len(grid), len(grid[0])
    prev := make([][16]int, n)
    for i := 0; i < m; i++ {
        cur := make([][16]int, n)
        for j := 0; j < n; j++ {
            v := grid[i][j]
            if i == 0 && j == 0 {
                cur[j][v] = 1
                continue
            }
            for x := 0; x < 16; x++ {
                total := 0
                if i > 0 {
                    total += prev[j][x^v]
                }
                if j > 0 {
                    total += cur[j-1][x^v]
                }
                cur[j][x] = total % MOD
            }
        }
        prev = cur
    }
    return prev[n-1][k]
}
