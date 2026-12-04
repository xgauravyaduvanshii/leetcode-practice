// LeetCode 4025. Minimize the Maximum Waiting Time at Synchronized Traffic Lights — Medium
// https://leetcode.com/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/
// Submission 2209297920 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — every car can use
// the light with the longest green phase, maxGreen. A car arriving
// at residue r = t % period waits 0 while r < maxGreen and
// period - r otherwise, and the answer is the worst wait over all
// cars.
class Solution {
    fun minPenalty(period: Int, lights: IntArray, arrivalTime: IntArray): Int {
        val maxGreen = lights.maxOrNull() ?: 0
        var ans = 0
        for (t in arrivalTime) {
            val r = t % period
            if (r >= maxGreen) ans = maxOf(ans, period - r)
        }
        return ans
    }
}
