// LeetCode 3613. Minimize Maximum Component Cost — Medium
// https://leetcode.com/problems/minimize-maximum-component-cost/
// Submission 2207971979 — Accepted, C# (663/663)
//
// My thinking: same idea as the Python version — for a candidate
// limit X, keeping only the edges of weight at most X leaves
// components that each cost at most X, so the test is whether
// those kept edges leave at most k components. The test is
// monotone in X, so I binary-search the smallest feasible X over
// the sorted distinct edge weights. A union-find counts the
// components. If k >= n every node can stand alone and the
// answer is 0.
public class Solution {
    public int MinCost(int n, int[][] edges, int k) {
        if (k >= n) return 0;
        var weights = new SortedSet<int>();
        foreach (var e in edges) weights.Add(e[2]);
        var sorted = new List<int>(weights);

        bool Feasible(int limit) {
            var parent = new int[n];
            for (int i = 0; i < n; i++) parent[i] = i;
            int Find(int x) {
                while (parent[x] != x) {
                    parent[x] = parent[parent[x]];
                    x = parent[x];
                }
                return x;
            }
            int comps = n;
            foreach (var e in edges) {
                if (e[2] > limit) continue;
                int ru = Find(e[0]), rv = Find(e[1]);
                if (ru != rv) {
                    parent[ru] = rv;
                    comps--;
                    if (comps <= k) return true;
                }
            }
            return comps <= k;
        }

        int lo = 0, hi = sorted.Count - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (Feasible(sorted[mid])) hi = mid;
            else lo = mid + 1;
        }
        return sorted[lo];
    }
}
