// 3265. Count Almost Equal Pairs I (Medium)
// https://leetcode.com/problems/count-almost-equal-pairs-i/
// Submission 2206964663 -- Accepted, Kotlin

class Solution {
    fun countPairs(nums: IntArray): Int {
        // My thinking:
        // Same as the Python version: two numbers are almost equal when one
        // can be turned into the other by swapping at most one pair of
        // digits, and I check both directions because a swap can drop a
        // leading zero (30 can become 3, but 3 can never become 30). I build
        // each number's reachable set and count every pair where either
        // number sits in the other's set.
        fun reachable(x: Int): Set<Int> {
            val digits = x.toString().toCharArray()
            val out = mutableSetOf(x)
            for (p in digits.indices) {
                for (q in p + 1 until digits.size) {
                    val tmp = digits[p]
                    digits[p] = digits[q]
                    digits[q] = tmp
                    out.add(String(digits).toInt())
                    val tmp2 = digits[p]
                    digits[p] = digits[q]
                    digits[q] = tmp2
                }
            }
            return out
        }
        val reaches = nums.map { reachable(it) }
        var ans = 0
        for (i in nums.indices) {
            for (j in i + 1 until nums.size) {
                if (nums[j] in reaches[i] || nums[i] in reaches[j]) {
                    ans++
                }
            }
        }
        return ans
    }
}
