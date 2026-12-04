// LeetCode 3968. Maximum Manhattan Distance After All Moves — Medium
// https://leetcode.com/problems/maximum-manhattan-distance-after-all-moves/
// Submission 2208993775 — Accepted, Go (700/700 testcases)
//
// My thinking: same idea as the Python version — the fixed moves
// decide where I end up: R minus L on the x axis, U minus D on
// the y axis. Each '_' can be replaced by any direction, and I can
// always point it so it pushes me one step further from the origin
// along the axis I am already on (or start a new axis when I am at
// zero), so every '_' adds exactly one to the Manhattan distance.
// The answer is therefore the absolute x displacement plus the
// absolute y displacement plus the number of '_' moves.

func maxDistance(moves string) int {
	x, y, k := 0, 0, 0
	for _, c := range moves {
		switch c {
		case 'R':
			x++
		case 'L':
			x--
		case 'U':
			y++
		case 'D':
			y--
		case '_':
			k++
		}
	}
	if x < 0 {
		x = -x
	}
	if y < 0 {
		y = -y
	}
	return x + y + k
}
