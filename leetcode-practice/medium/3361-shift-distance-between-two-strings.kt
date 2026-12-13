// LeetCode 3361. Shift Distance Between Two Strings — Medium
// https://leetcode.com/problems/shift-distance-between-two-strings/
// Submission 2207240850 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — each position is
// priced on its own, since turning s[i] into t[i] never affects any
// other position. From a letter I can walk forward (each step from
// letter j costs nextCost[j]) or backward (each step from letter j
// costs previousCost[j]), wrapping around the alphabet, and I take
// the cheaper of the two walks. Prefix sums over the two cost arrays
// doubled to length 52 price any walk of up to 25 steps with a single
// subtraction.

class Solution {
    fun shiftDistance(s: String, t: String, nextCost: IntArray, previousCost: IntArray): Long {
        val nextPref = LongArray(53)
        val prevPref = LongArray(53)
        for (i in 0 until 52) {
            nextPref[i + 1] = nextPref[i] + nextCost[i % 26]
            prevPref[i + 1] = prevPref[i] + previousCost[i % 26]
        }
        var total = 0L
        for (idx in s.indices) {
            val x = s[idx] - 'a'
            val y = t[idx] - 'a'
            // Forward walk: y - x steps, stepping from x, x+1, ...
            val fwd = (y - x + 26) % 26
            val fwdCost = nextPref[x + fwd] - nextPref[x]
            // Backward walk: x - y steps, stepping from x, x-1, ...
            // (read from the doubled array at offset +26 so the
            // window never runs off the front of the prefix sums).
            val bwd = (x - y + 26) % 26
            val bwdCost = prevPref[x + 27] - prevPref[x + 27 - bwd]
            total += minOf(fwdCost, bwdCost)
        }
        return total
    }
}
