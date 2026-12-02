// LeetCode 3593. Minimum Increments to Equalize Leaf Paths — Medium
// https://leetcode.com/problems/minimum-increments-to-equalize-leaf-paths/
// Submission 2207854997 — Accepted, TypeScript (558/558)
//
// My thinking: same idea as the Python version — root the tree at
// 0 and work bottom-up. down[u] is the largest root-to-leaf path
// sum inside u's subtree (cost[u] plus the largest child down, or
// just cost[u] for a leaf). Every child whose down is below the
// largest sibling down must be raised by the gap, and the only
// node on every leaf path of that child's subtree is the child
// itself, so each deficient child counts exactly one node.
function minIncrease(n: number, edges: number[][], cost: number[]): number {
    const adj: number[][] = Array.from({ length: n }, () => []);
    for (const [u, v] of edges) {
        adj[u].push(v);
        adj[v].push(u);
    }
    let ans = 0;
    function dfs(u: number, parent: number): number {
        const childDown: number[] = [];
        for (const v of adj[u]) {
            if (v !== parent) childDown.push(dfs(v, u));
        }
        if (childDown.length === 0) return cost[u];
        const top = Math.max(...childDown);
        for (const d of childDown) {
            if (d < top) ans++;
        }
        return cost[u] + top;
    }
    dfs(0, -1);
    return ans;
}
