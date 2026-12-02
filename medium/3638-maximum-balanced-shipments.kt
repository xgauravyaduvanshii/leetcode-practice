// LeetCode 3638. Maximum Balanced Shipments — Medium
// https://leetcode.com/problems/maximum-balanced-shipments/
// Submission 2208005656 — Accepted, Kotlin (758/758)
//
// My thinking: same idea as the Python version — a shipment
// ending at i is balanced exactly when some parcel before i
// inside it is heavier than weight[i], since the last parcel
// must be strictly lighter than the shipment's max. So the latest
// start that can work is the nearest previous index j with
// weight[j] > weight[i]: any start after j has every parcel at
// most weight[i] and can never be balanced, while any earlier
// start is also balanced but leaves no more parcels free than
// starting at j. A strictly decreasing monotonic stack finds that
// j for every i in one pass (pop while the stack top is at most
// weight[i]). Then best[t] = max balanced shipments using the
// first t parcels: either skip parcel i (best[i]) or end a
// shipment at i starting at j (best[j] + 1). O(n) time, O(n)
// extra space.
class Solution {
    fun maxBalancedShipments(weight: IntArray): Int {
        val n = weight.size
        // prev[i] = nearest previous index j with weight[j] > weight[i].
        val prev = IntArray(n) { -1 }
        val stack = ArrayDeque<Int>()
        for (i in weight.indices) {
            while (stack.isNotEmpty() && weight[stack.last()] <= weight[i]) {
                stack.removeLast()
            }
            prev[i] = if (stack.isEmpty()) -1 else stack.last()
            stack.addLast(i)
        }
        val best = IntArray(n + 1)
        for (i in weight.indices) {
            best[i + 1] = best[i]
            val j = prev[i]
            if (j >= 0) {
                best[i + 1] = maxOf(best[i + 1], best[j] + 1)
            }
        }
        return best[n]
    }
}
