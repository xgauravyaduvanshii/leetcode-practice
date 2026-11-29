// LeetCode 2866. Beautiful Towers II — Medium
// https://leetcode.com/problems/beautiful-towers-ii/
// Submission 2205944287 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — sweep from the
// left with a monotonic stack to get the best mountain sum ending
// at each tower, sweep from the right for the best sum starting at
// each tower, then take the largest left[i] + right[i] -
// maxHeights[i]. The stack remembers how many towers each height
// covers, so a shorter tower re-counts the taller ones it caps.
class Solution {
    fun maximumSumOfHeights(maxHeights: List<Int>): Long {
        val n = maxHeights.size
        val left = LongArray(n)
        val stack = ArrayDeque<Pair<Long, Long>>()
        var total = 0L
        for (i in 0 until n) {
            val h = maxHeights[i].toLong()
            var cnt = 1L
            while (stack.isNotEmpty() && stack.last().first > h) {
                val (hh, cc) = stack.removeLast()
                total -= hh * cc
                cnt += cc
            }
            stack.addLast(h to cnt)
            total += h * cnt
            left[i] = total
        }
        val right = LongArray(n)
        stack.clear()
        total = 0L
        for (i in n - 1 downTo 0) {
            val h = maxHeights[i].toLong()
            var cnt = 1L
            while (stack.isNotEmpty() && stack.last().first > h) {
                val (hh, cc) = stack.removeLast()
                total -= hh * cc
                cnt += cc
            }
            stack.addLast(h to cnt)
            total += h * cnt
            right[i] = total
        }
        var ans = 0L
        for (i in 0 until n) {
            ans = maxOf(ans, left[i] + right[i] - maxHeights[i])
        }
        return ans
    }
}
