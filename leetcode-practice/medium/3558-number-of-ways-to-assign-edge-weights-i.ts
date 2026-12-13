// LeetCode 3558. Number of Ways to Assign Edge Weights I — Medium
// https://leetcode.com/problems/number-of-ways-to-assign-edge-weights-i/
// Submission 2207807307 — Accepted, TypeScript (738/738)
//
// My thinking: same idea as the Python version — only the edges
// on the path from the root to a deepest node matter, and every
// deepest node sits at the same depth d, so that path always has
// d edges. Each edge is 1 or 2, and the sum is odd exactly when
// an odd number of the edges are 1 — half of the 2^d assignments
// do that. So the answer is 2^(d-1) mod 1e9+7. I find d with a
// BFS from node 1.
function assignEdgeWeights(edges: number[][]): number {
    const MOD = 1_000_000_007;
    const n = edges.length + 1;
    const adj: number[][] = Array.from({ length: n + 1 }, () => []);
    for (const [u, v] of edges) {
        adj[u].push(v);
        adj[v].push(u);
    }
    const depth = new Array<number>(n + 1).fill(-1);
    depth[1] = 0;
    const queue = [1];
    let maxDepth = 0;
    for (let head = 0; head < queue.length; head++) {
        const u = queue[head];
        for (const v of adj[u]) {
            if (depth[v] === -1) {
                depth[v] = depth[u] + 1;
                maxDepth = Math.max(maxDepth, depth[v]);
                queue.push(v);
            }
        }
    }
    let ans = 1;
    for (let i = 0; i < maxDepth - 1; i++) {
        ans = (ans * 2) % MOD;
    }
    return ans;
};
