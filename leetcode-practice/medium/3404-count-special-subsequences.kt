// LeetCode 3404. Count Special Subsequences — Medium
// https://leetcode.com/problems/count-special-subsequences/
// Submission 2207305840 — Accepted, Kotlin

// My thinking: the condition nums[p] * nums[r] == nums[q] * nums[s] is
// the same as nums[p] / nums[q] == nums[s] / nums[r], so a quadruple is
// fixed by two pairs with the same reduced ratio: a left pair (p, q)
// with p <= q - 2 and a right pair (s, r) with s >= r + 2. I group
// every left pair by its reduced ratio and record its q, and every
// right pair by its reduced ratio and record its r; both lists come out
// sorted because I sweep q and r in increasing order. For one ratio,
// every left pair combines with every right pair whose r is at least
// q + 2 (the gap r - q must be more than 1), which I count with an
// upper-bound search per q. Values are at most
// 1000, so a reduced ratio packs into one Long key exactly.
class Solution {
    fun numberOfSubsequences(nums: IntArray): Long {
        val n = nums.size
        val left = HashMap<Long, MutableList<Int>>()
        for (q in 2 until n) {
            for (p in 0 until q - 1) {
                val a = nums[p]
                val b = nums[q]
                val g = gcd(a, b)
                val key = (a / g).toLong() * 1001L + (b / g)
                left.getOrPut(key) { mutableListOf() }.add(q)
            }
        }
        val right = HashMap<Long, MutableList<Int>>()
        for (r in 0 until n - 2) {
            for (s in r + 2 until n) {
                val a = nums[s]
                val b = nums[r]
                val g = gcd(a, b)
                val key = (a / g).toLong() * 1001L + (b / g)
                right.getOrPut(key) { mutableListOf() }.add(r)
            }
        }
        var ans = 0L
        for ((key, qs) in left) {
            val rs = right[key] ?: continue
            for (q in qs) {
                ans += (rs.size - upperBound(rs, q + 1))
            }
        }
        return ans
    }

    private fun upperBound(list: List<Int>, value: Int): Int {
        var lo = 0
        var hi = list.size
        while (lo < hi) {
            val mid = (lo + hi) / 2
            if (list[mid] <= value) lo = mid + 1 else hi = mid
        }
        return lo
    }

    private fun gcd(a: Int, b: Int): Int = if (b == 0) a else gcd(b, a % b)
}
