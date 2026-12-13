// LeetCode 3071. Minimum Operations to Write the Letter Y on a Grid — Medium
// https://leetcode.com/problems/minimum-operations-to-write-the-letter-y-on-a-grid/
// Submission 2206412276 — Accepted, Go
//
// My thinking: same idea as the Python version — mark the Y cells
// (both top diagonals to the centre, then the vertical line down),
// count the values in the Y group and in the rest, and try all six
// pairs of different values for the two groups.
func minimumOperations(grid [][]int) int {
	n := len(grid)
	mid := n / 2
	isY := make([][]bool, n)
	for i := range isY {
		isY[i] = make([]bool, n)
	}
	for i := 0; i <= mid; i++ {
		isY[i][i] = true
		isY[i][n-1-i] = true
	}
	for i := mid + 1; i < n; i++ {
		isY[i][mid] = true
	}
	var cntY, cntN [3]int
	yTotal := 0
	for r := 0; r < n; r++ {
		for c := 0; c < n; c++ {
			if isY[r][c] {
				cntY[grid[r][c]]++
				yTotal++
			} else {
				cntN[grid[r][c]]++
			}
		}
	}
	nTotal := n*n - yTotal
	best := 1 << 30
	for a := 0; a < 3; a++ {
		for b := 0; b < 3; b++ {
			if a == b {
				continue
			}
			if ops := (yTotal - cntY[a]) + (nTotal - cntN[b]); ops < best {
				best = ops
			}
		}
	}
	return best
}
