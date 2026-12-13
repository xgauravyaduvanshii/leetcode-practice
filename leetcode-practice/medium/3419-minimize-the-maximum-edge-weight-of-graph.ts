// LeetCode 3419. Minimize the Maximum Edge Weight of Graph — Medium
// https://leetcode.com/problems/minimize-the-maximum-edge-weight-of-graph/
// Submission 2207335824 — Accepted, TypeScript

// My thinking: the threshold condition looks restrictive, but it is
// not: threshold is at least 1, so once every node can reach node 0 I
// can keep exactly one outgoing edge per node — the first step of a
// shortest path to 0 — and every node ends up with out-degree 1, which
// satisfies any threshold. So the only real condition is reachability:
// a weight limit W works exactly when every node reaches node 0 using
// only edges of weight at most W, which I test with a reverse BFS from
// node 0. That condition is monotone in W (a larger limit only adds
// edges), so I binary-search the smallest working W. If even the
// largest weight 1,000,000 fails, the answer is -1.
function minMaxWeight(n: number, edges: number[][], threshold: number): number {
    function feasible(w: number): boolean {
        const rev: number[][] = Array.from({ length: n }, () => []);
        for (const [a, b, wt] of edges) {
            if (wt <= w) rev[b].push(a);
        }
        const seen = new Array<boolean>(n).fill(false);
        seen[0] = true;
        const stack = [0];
        while (stack.length) {
            const u = stack.pop()!;
            for (const v of rev[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    stack.push(v);
                }
            }
        }
        return seen.every(Boolean);
    }

    if (!feasible(1_000_000)) return -1;
    let lo = 1, hi = 1_000_000;
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (feasible(mid)) hi = mid; else lo = mid + 1;
    }
    return lo;
}
