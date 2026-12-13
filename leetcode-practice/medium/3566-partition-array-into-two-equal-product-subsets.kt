// LeetCode 3566. Partition Array into Two Equal Product Subsets — Medium
// https://leetcode.com/problems/partition-array-into-two-equal-product-subsets/
// Submission 2207814799 — Accepted, Kotlin (721/721)
//
// My thinking: same idea as the Python version — the two subsets
// must multiply to the same target, so a subset with product
// target whose complement also has product target is exactly
// what I need, and with at most 12 numbers I can enumerate
// every subset mask. I never multiply the whole array: target
// squared can overflow a Long, so I check the subset and its
// complement separately, stopping each product the moment it
// passes target — every factor is at least 1, so a product that
// has passed target can never come back down, and capping keeps
// every intermediate value far inside Long range.
class Solution {
    fun checkEqualPartitions(nums: IntArray, target: Long): Boolean {
        fun cappedProduct(mask: Int): Long {
            var product = 1L
            for (i in nums.indices) {
                if (mask and (1 shl i) != 0) {
                    product *= nums[i]
                    if (product > target) {
                        return product
                    }
                }
            }
            return product
        }
        val n = nums.size
        val full = (1 shl n) - 1
        for (mask in 1 until full) {
            if (cappedProduct(mask) == target && cappedProduct(full xor mask) == target) {
                return true
            }
        }
        return false
    }
}
