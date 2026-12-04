// LeetCode 3960. Frequency Balance Subarray — Medium
// https://leetcode.com/problems/frequency-balance-subarray/
// Submission 2208987454 — Accepted, Kotlin (922/922 testcases)
//
// My thinking: same idea as the Python version — I try every left
// edge and grow the right edge one step at a time, keeping the
// count of each value (freq), the count of each frequency (fof),
// and how many distinct values the window holds. A window is
// balanced when it has a single distinct value, or when exactly
// two frequencies appear and the larger is twice the smaller. Every
// window is examined once, so the longest balanced one I see is
// the answer.
class Solution {
    fun getLength(nums: IntArray): Int {
        val n = nums.size
        var ans = 1
        for (i in 0 until n) {
            val freq = HashMap<Int, Int>()
            val fof = HashMap<Int, Int>()
            var distinct = 0
            for (j in i until n) {
                val x = nums[j]
                val old = freq.getOrDefault(x, 0)
                if (old > 0) {
                    val c = fof[old]!! - 1
                    if (c == 0) fof.remove(old) else fof[old] = c
                } else {
                    distinct++
                }
                val nw = old + 1
                freq[x] = nw
                fof[nw] = fof.getOrDefault(nw, 0) + 1
                if (distinct == 1) {
                    ans = maxOf(ans, j - i + 1)
                } else if (fof.size == 2) {
                    val keys = fof.keys.sorted()
                    val a = keys[0]
                    val b = keys[1]
                    if (b == 2 * a) ans = maxOf(ans, j - i + 1)
                }
            }
        }
        return ans
    }
}
