// 3334. Find the Maximum Factor Score of Array (Medium)
// https://leetcode.com/problems/find-the-maximum-factor-score-of-array/
// Submission 2207120908 -- Accepted, Kotlin

class Solution {
    fun maxScore(nums: IntArray): Long {
        // My thinking:
        // Same as the Python version: with at most 100 numbers, each at
        // most 30, I just try removing nothing and removing each single
        // element, and keep the best GCD-times-LCM score. A single
        // number scores its own square and an empty list scores 0. The
        // score fits in a Long because the LCM of numbers up to 30 is
        // under 2.4e8, so the product stays well below 2^63.
        fun gcd(a: Long, b: Long): Long = if (b == 0L) a else gcd(b, a % b)
        fun score(arr: List<Int>): Long {
            if (arr.isEmpty()) return 0L
            var g = 0L
            var l = 1L
            for (x in arr) {
                val v = x.toLong()
                g = gcd(g, v)
                l = l * v / gcd(l, v)
            }
            return g * l
        }
        var best = score(nums.toList())
        for (i in nums.indices) {
            val rest = nums.filterIndexed { idx, _ -> idx != i }
            best = maxOf(best, score(rest))
        }
        return best
    }
}
