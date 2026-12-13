// LeetCode 3675. Minimum Operations to Transform String — Medium
// https://leetcode.com/problems/minimum-operations-to-transform-string/
// Submission 2208077445 — Accepted, Kotlin (952/952)
//
// My thinking: same idea as the Python version — one
// operation advances every copy of a chosen letter by one
// step (circularly), so a letter c needs (26 - (c - 'a'))
// % 26 operations to reach 'a'. Advancing the letter that
// is farthest from 'a' first lets every other letter merge
// into it on the way (once two letters become equal they
// move together), so no letter ever needs more operations
// than the farthest one, and the farthest one needs exactly
// its own distance. The answer is the largest circular
// forward distance of any letter to 'a'. O(n) time, O(1)
// extra space.
class Solution {
    fun minOperations(s: String): Int {
        var best = 0
        for (c in s) {
            val dist = (26 - (c - 'a')) % 26
            if (dist > best) best = dist
        }
        return best
    }
}
