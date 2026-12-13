// 3310. Remove Methods From Project (Medium)
// https://leetcode.com/problems/remove-methods-from-project/
// Submission 2207100224 -- Accepted, Kotlin

class Solution {
    fun remainingMethods(n: Int, k: Int, invocations: Array<IntArray>): List<Int> {
        // My thinking:
        // Same as the Python version: the suspicious methods are k plus
        // everything reachable from it, so I walk the invocation graph
        // from k. The group can only be removed when no method outside
        // it invokes one inside it; if any invocation crosses that
        // boundary, nothing is removed, otherwise the answer is every
        // method that is not suspicious.
        val graph = Array(n) { mutableListOf<Int>() }
        for (inv in invocations) {
            graph[inv[0]].add(inv[1])
        }
        val suspicious = BooleanArray(n)
        val stack = ArrayDeque<Int>()
        suspicious[k] = true
        stack.add(k)
        while (stack.isNotEmpty()) {
            val u = stack.removeLast()
            for (v in graph[u]) {
                if (!suspicious[v]) {
                    suspicious[v] = true
                    stack.add(v)
                }
            }
        }
        for (inv in invocations) {
            if (!suspicious[inv[0]] && suspicious[inv[1]]) {
                return (0 until n).toList()
            }
        }
        return (0 until n).filter { !suspicious[it] }
    }
}
