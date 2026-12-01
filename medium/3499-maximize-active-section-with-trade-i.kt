// LeetCode 3499. Maximize Active Section with Trade I — Medium
// https://leetcode.com/problems/maximize-active-section-with-trade-i/
// Submission 2207473537 — Accepted, Kotlin

// My thinking: same idea as the Python version — a trade first turns
// one '1'-block that is surrounded by '0's into '0's, then turns one
// '0'-block surrounded by '1's into '1's. The best trade picks a
// '1'-block with a '0'-block on each side: zeroing it merges the two
// neighbouring '0'-blocks (plus the block itself) into one big
// '0'-block, and filling that whole block gains exactly the two
// neighbours' lengths — the zeroed block's own length cancels out,
// since it is lost and then regained. So the answer is the original
// number of '1's plus the largest sum of the two '0'-runs flanking
// any interior '1'-run. The '1's added at both ends make the edge runs
// look like ordinary blocks but can never be the traded block
// themselves; if there is no interior '1'-run, no trade is possible
// and the answer is just the count of '1's.
class Solution {
    fun maxActiveSectionsAfterTrade(s: String): Int {
        var total = 0
        for (ch in s) if (ch == '1') total++
        val t = "1" + s + "1"
        val runs = ArrayList<Pair<Char, Int>>()
        var cur = t[0]
        var cnt = 1
        for (i in 1 until t.length) {
            if (t[i] == cur) cnt++
            else {
                runs.add(Pair(cur, cnt))
                cur = t[i]
                cnt = 1
            }
        }
        runs.add(Pair(cur, cnt))
        var best = 0
        for (i in 1 until runs.size - 1) {
            if (runs[i].first == '1') {
                best = maxOf(best, runs[i - 1].second + runs[i + 1].second)
            }
        }
        return total + best
    }
}
