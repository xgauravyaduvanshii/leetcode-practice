// LeetCode 4112. Maximize Score After Zeroing Subtrees — Medium
// https://leetcode.com/problems/maximize-score-after-zeroing-subtrees/
// Submission 2209505556 — Accepted, Java
//
// My thinking: same idea as the Python version — I process the tree
// bottom-up. A leaf keeps its score. For an internal node, its value
// is its own score plus the best values of its children — except that
// one child subtree may (op 0) or must (op 1) be zeroed, and the best
// choice is always the child with the smallest value: zeroing it is
// forced when op is 1, and worth it when op is 0 exactly when that
// smallest value is negative.
class Solution {
    public int maxScore(int[] parent, int[] op, int[] score) {
        int n = parent.length;
        java.util.List<java.util.List<Integer>> children = new java.util.ArrayList<>();
        for (int i = 0; i < n; i++) children.add(new java.util.ArrayList<>());
        for (int i = 1; i < n; i++) children.get(parent[i]).add(i);
        int[] order = new int[n];
        int orderSize = 0;
        java.util.ArrayDeque<Integer> stack = new java.util.ArrayDeque<>();
        stack.add(0);
        while (!stack.isEmpty()) {
            int u = stack.removeLast();
            order[orderSize++] = u;
            for (int v : children.get(u)) stack.add(v);
        }
        long[] dp = new long[n];
        for (int i = orderSize - 1; i >= 0; i--) {
            int u = order[i];
            if (children.get(u).isEmpty()) {
                dp[u] = score[u];
            } else {
                long total = score[u];
                long mn = Long.MAX_VALUE;
                for (int v : children.get(u)) {
                    total += dp[v];
                    if (dp[v] < mn) mn = dp[v];
                }
                if (op[u] == 1 || mn < 0) total -= mn;
                dp[u] = total;
            }
        }
        return (int) dp[0];
    }
}
