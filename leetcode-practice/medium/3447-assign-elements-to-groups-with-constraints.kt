// LeetCode 3447. Assign Elements to Groups with Constraints — Medium
// https://leetcode.com/problems/assign-elements-to-groups-with-constraints/
// Submission 2207399536 — Accepted, Kotlin

// My thinking: same idea as the Python version — for a group of size
// g, what matters is which divisors of g appear in elements, and the
// smallest index among them. Checking every element against every
// group would be far too slow, so turn the question around: keep, for
// each distinct element value, its first index, then sieve over
// multiples. For a value v with first index j, every multiple m of v
// can be assigned element j, so record j as a candidate answer for m
// and keep the smallest candidate seen. After the sieve, the answer
// for a group is simply the recorded value for its size, or -1 if
// nothing was ever recorded.
class Solution {
    fun assignElements(groups: IntArray, elements: IntArray): IntArray {
        val first = HashMap<Int, Int>()
        for (j in elements.indices) {
            if (elements[j] !in first) first[elements[j]] = j
        }
        val m = groups.max()
        val INF = Int.MAX_VALUE
        val best = IntArray(m + 1) { INF }
        for ((v, j) in first) {
            // Every multiple of v can take element j.
            var x = v
            while (x <= m) {
                if (j < best[x]) best[x] = j
                x += v
            }
        }
        return IntArray(groups.size) { i ->
            if (best[groups[i]] != INF) best[groups[i]] else -1
        }
    }
}
