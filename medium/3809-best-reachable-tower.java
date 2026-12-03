// LeetCode 3809. Best Reachable Tower — Medium
// https://leetcode.com/problems/best-reachable-tower/
// Submission 2208566602 — Accepted, Java (1001/1001)
//
// My thinking: a tower counts only if its Manhattan distance from the
// center is within the radius, so I walk through all the towers once
// and keep the best reachable one seen so far. A tower replaces the
// current best when its quality is higher, or when the quality ties
// and its coordinates are lexicographically smaller. If nothing is
// reachable, the answer is [-1, -1].
class Solution {
    public int[] bestTower(int[][] towers, int[] center, int radius) {
        int[] best = null;
        int bestQ = -1;
        int cx = center[0];
        int cy = center[1];
        for (int[] t : towers) {
            int x = t[0];
            int y = t[1];
            int q = t[2];
            if (Math.abs(x - cx) + Math.abs(y - cy) <= radius) {
                if (q > bestQ || (q == bestQ && (best == null || x < best[0] || (x == best[0] && y < best[1])))) {
                    bestQ = q;
                    best = new int[]{x, y};
                }
            }
        }
        return best != null ? best : new int[]{-1, -1};
    }
}
