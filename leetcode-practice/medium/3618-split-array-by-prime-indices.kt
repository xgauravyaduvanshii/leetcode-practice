// LeetCode 3618. Split Array by Prime Indices — Medium
// https://leetcode.com/problems/split-array-by-prime-indices/
// Submission 2207975140 — Accepted, Kotlin (730/730)
//
// My thinking: same idea as the Python version — only the index
// matters, so I sieve the indices 0..n-1 once with the sieve of
// Eratosthenes (0 and 1 are not prime) and accumulate a signed
// difference: add values at prime indices, subtract the rest.
// The absolute value of that difference is |sum(A) - sum(B)|.
// Values reach 1e9 and n reaches 1e5, so the sums need Long.
class Solution {
    fun splitArray(nums: IntArray): Long {
        val n = nums.size
        val isPrime = BooleanArray(n) { true }
        if (n > 0) isPrime[0] = false
        if (n > 1) isPrime[1] = false
        var i = 2
        while (i * i < n) {
            if (isPrime[i]) {
                var j = i * i
                while (j < n) {
                    isPrime[j] = false
                    j += i
                }
            }
            i++
        }
        var diff = 0L
        for (idx in nums.indices) {
            if (isPrime[idx]) diff += nums[idx].toLong()
            else diff -= nums[idx].toLong()
        }
        return kotlin.math.abs(diff)
    }
}
