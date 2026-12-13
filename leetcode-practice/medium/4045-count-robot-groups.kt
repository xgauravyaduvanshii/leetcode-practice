// LeetCode 4045. Count Robot Groups — Medium
// https://leetcode.com/problems/count-robot-groups/
// Submission 2209321953 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — robots whose
// consecutive positions differ by at most `distance` merge into one
// group, and the merged group takes the speed of its rightmost robot,
// so I scan left to right, starting a new group whenever the gap is
// too big and otherwise overwriting the current group's speed with
// the new rightmost robot's speed. After that the groups behave like
// car fleets moving right: scanning from right to left, a group forms
// its own fleet when its speed is no greater than the fleet ahead of
// it (it never catches up), and otherwise it merges into that fleet.
class Solution {
    fun countGroups(position: IntArray, speed: IntArray, distance: Int): Int {
        val groups = ArrayList<Int>()
        for (i in position.indices) {
            if (i == 0 || position[i] - position[i - 1] > distance) {
                groups.add(speed[i])
            } else {
                groups[groups.size - 1] = speed[i]
            }
        }
        var ans = 0
        var fleet: Int? = null
        for (v in groups.asReversed()) {
            if (fleet == null || v <= fleet) {
                ans++
                fleet = v
            }
        }
        return ans
    }
}
