// LeetCode 3755. Find Maximum Balanced XOR Subarray Length — Medium
// https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/
// Submission 2208405569 — Accepted, Kotlin (598/598)
//
// My thinking: a subarray has XOR zero exactly when its two
// bounding prefix XORs are equal, and it has equal evens and
// odds exactly when its two bounding even-minus-odd counts
// are equal. So I track the pair (prefix XOR, even-odd
// balance) as I scan, remember the first index where each
// pair appeared, and the longest subarray ending here is the
// distance back to that first occurrence.
class Solution {
    fun maxBalancedSubarray(nums: IntArray): Int {
        val earliest = HashMap<Pair<Int, Int>, Int>()
        earliest[Pair(0, 0)] = -1
        var prefixXor = 0
        var diff = 0
        var answer = 0
        for (i in nums.indices) {
            val x = nums[i]
            prefixXor = prefixXor xor x
            diff += if (x % 2 == 0) 1 else -1
            val key = Pair(prefixXor, diff)
            val first = earliest[key]
            if (first != null) {
                answer = maxOf(answer, i - first)
            } else {
                earliest[key] = i
            }
        }
        return answer
    }
}
