// LeetCode 4067. Longest Subarray With Restricted Pair Sums — Medium
// https://leetcode.com/problems/longest-subarray-with-restricted-pair-sums/
// Submission 2209438792 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a subarray is valid
// when no three distinct indices i, j, k inside it satisfy
// nums[i] + nums[j] == nums[k]. I slide a window keeping value
// frequencies plus `bad`, the number of violating triples in it.
// Adding x creates a triple either as the sum (a pair already in
// the window adding to x) or as an addend (a pair y, x+y already in
// the window); removing the leftmost value subtracts the triples it
// took part in. While bad > 0 I shrink from the left; the longest
// window seen is the answer.
class Solution {
    fun maxSubarray(nums: IntArray): Int {
        val freq = IntArray(501)
        var bad = 0
        var ans = 0
        var left = 0

        fun asSum(x: Int): Int {
            var c = 0
            for (a in 1 until x) {
                val b = x - a
                if (a < b) c += freq[a] * freq[b]
                else if (a == b) c += freq[a] * (freq[a] - 1) / 2
            }
            return c
        }

        fun asAddend(x: Int): Int {
            var c = 0
            for (y in 1..500 - x) {
                if (freq[y] != 0 && freq[x + y] != 0) c += freq[y] * freq[x + y]
            }
            return c
        }

        for ((right, x) in nums.withIndex()) {
            bad += asSum(x) + asAddend(x)
            freq[x]++
            while (bad > 0) {
                val y = nums[left]
                freq[y]--
                bad -= asSum(y) + asAddend(y)
                left++
            }
            ans = maxOf(ans, right - left + 1)
        }
        return ans
    }
}
