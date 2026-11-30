// LeetCode 3021. Alice and Bob Playing Flower Game — Medium
// https://leetcode.com/problems/alice-and-bob-playing-flower-game/
// Submission 2206371214 — Accepted, Go
//
// My thinking: same idea as the Python version — Alice wins exactly
// when x + y is odd, so the winning pairs are (odd, even) and
// (even, odd); I count how many of each parity sit in the two
// ranges and multiply them out.
func flowerGame(n int, m int) int {
    oddN, evenN := (n+1)/2, n/2
    oddM, evenM := (m+1)/2, m/2
    return oddN*evenM + evenN*oddM
}
