// LeetCode 3653. XOR After Range Multiplication Queries I — Medium
// https://leetcode.com/problems/xor-after-range-multiplication-queries-i/
// Submission 2208039009 — Accepted, Kotlin (999/999)
//
// My thinking: same idea as the Python version — the limits
// are small (n and q are at most 10^3), so the straightforward
// simulation is fast enough: each query touches at most n/k + 1
// positions, so the total work is at most about 10^6 updates.
// For each query [l, r, k, v] I step idx from l to r in
// increments of k and multiply nums[idx] by v modulo
// 1,000,000,007, exactly as the statement says. After all
// queries I XOR every element together for the answer. The
// multiplication uses Long because nums[idx] can reach 10^9
// and v can reach 10^5, so their product overflows an Int.
// O(q * n / k) time, O(1) extra space.
class Solution {
    fun xorAfterQueries(nums: IntArray, queries: Array<IntArray>): Int {
        val mod = 1_000_000_007L
        for (query in queries) {
            val l = query[0]
            val r = query[1]
            val k = query[2]
            val v = query[3].toLong()
            var idx = l
            while (idx <= r) {
                nums[idx] = ((nums[idx].toLong() * v) % mod).toInt()
                idx += k
            }
        }
        var ans = 0
        for (x in nums) {
            ans = ans xor x
        }
        return ans
    }
}
