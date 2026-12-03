// LeetCode 3857. Minimum Cost to Split into Ones — Medium
// https://leetcode.com/problems/minimum-cost-to-split-into-ones/
// Submission 2208754547 — Accepted, Kotlin (500/500)
//
// My thinking: splitting a number x into a and b costs a * b, which is
// exactly the number of pairs of final ones separated by that split —
// every pair of the n ones is separated at exactly one split, the split
// of their lowest common ancestor in the splitting tree. So the total
// cost does not depend on the split order at all: it is just the number
// of unordered pairs of ones, n * (n - 1) / 2.

class Solution {
    fun minCost(n: Int): Int {
        return n * (n - 1) / 2
    }
}
