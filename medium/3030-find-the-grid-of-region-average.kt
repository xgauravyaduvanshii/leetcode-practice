// LeetCode 3030. Find the Grid of Region Average — Medium
// https://leetcode.com/problems/find-the-grid-of-region-average/
// Submission 2206383329 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — slide every 3x3
// window over the image, keep the ones whose neighbouring pixels
// all differ by at most threshold, and add each valid window's
// floored average to its nine cells; a cell's answer is the floored
// average of the region averages covering it, or its own value when
// no region covers it.
class Solution {
    fun resultGrid(image: Array<IntArray>, threshold: Int): Array<IntArray> {
        val m = image.size
        val n = image[0].size
        val sums = Array(m) { IntArray(n) }
        val cnts = Array(m) { IntArray(n) }
        for (i in 0..m - 3) {
            for (j in 0..n - 3) {
                var ok = true
                var total = 0
                for (r in i..i + 2) {
                    for (c in j..j + 2) {
                        total += image[r][c]
                        if (c < j + 2 && Math.abs(image[r][c] - image[r][c + 1]) > threshold) ok = false
                        if (r < i + 2 && Math.abs(image[r][c] - image[r + 1][c]) > threshold) ok = false
                    }
                }
                if (!ok) continue
                val avg = total / 9
                for (r in i..i + 2) {
                    for (c in j..j + 2) {
                        sums[r][c] += avg
                        cnts[r][c]++
                    }
                }
            }
        }
        return Array(m) { r ->
            IntArray(n) { c -> if (cnts[r][c] == 0) image[r][c] else sums[r][c] / cnts[r][c] }
        }
    }
}
