// LeetCode 4001. Aggregate Two Time Series — Medium
// https://leetcode.com/problems/aggregate-two-time-series/
// Submission 2209243365 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a timestamp
// missing from one series takes that series' next available value,
// or 0 if there is none. Scanning the merged timestamps from
// largest to smallest carries each series' latest seen value
// forward as exactly that "next available" value, so each summed
// value is just the two carried values added together.
class Solution {
    fun aggregateTimeSeries(series1: Array<IntArray>, series2: Array<IntArray>): List<List<Int>> {
        val map1 = HashMap<Int, Int>()
        val map2 = HashMap<Int, Int>()
        val timestamps = sortedSetOf<Int>()
        for (p in series1) {
            map1[p[0]] = p[1]
            timestamps.add(p[0])
        }
        for (p in series2) {
            map2[p[0]] = p[1]
            timestamps.add(p[0])
        }
        val result = ArrayList<List<Int>>()
        var value1 = 0
        var value2 = 0
        for (t in timestamps.reversed()) {
            if (map1.containsKey(t)) value1 = map1[t]!!
            if (map2.containsKey(t)) value2 = map2[t]!!
            result.add(listOf(t, value1 + value2))
        }
        result.reverse()
        return result
    }
}
