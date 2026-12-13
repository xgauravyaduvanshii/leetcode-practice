// LeetCode 4034. Minimum Bishop Moves to Reach Target — Medium
// https://leetcode.com/problems/minimum-bishop-moves-to-reach-target/
// Submission 2209305060 — Accepted, Go
//
// My thinking: same idea as the Python version — a bishop never
// changes the parity of row + column, so different parity means
// unreachable (-1). One shared diagonal means 1 move, and any
// other same-colour pair on an 8x8 board is reachable in 2 moves.
func minBishopMoves(source []int, target []int) int {
    sr, sc := source[0], source[1]
    tr, tc := target[0], target[1]
    if (sr+sc)%2 != (tr+tc)%2 {
        return -1
    }
    if sr-sc == tr-tc || sr+sc == tr+tc {
        return 1
    }
    return 2
}
