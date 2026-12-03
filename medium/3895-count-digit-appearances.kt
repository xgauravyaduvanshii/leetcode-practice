// LeetCode 3895. Count Digit Appearances — Medium
// https://leetcode.com/problems/count-digit-appearances/
// Submission 2208879401 — Accepted, Kotlin (751/751 testcases)
//
// My thinking: the question only asks how many times one digit shows
// up across the decimal spellings of all the numbers, so there is
// nothing to compute cleverly — I turn each number into its decimal
// string, count how many times the digit's character appears in it,
// and add those counts up. A number like 22 contributes two, a number
// that never contains the digit contributes zero.
class Solution {
    fun countDigitOccurrences(nums: IntArray, digit: Int): Int {
        val target = '0' + digit
        return nums.sumOf { x -> x.toString().count { c -> c == target } }
    }
}
