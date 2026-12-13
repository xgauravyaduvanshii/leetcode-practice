// LeetCode 4015. Weighted Sum of a Tree — Medium
// https://leetcode.com/problems/weighted-sum-of-a-tree/
// Submission 2209275653 — Accepted, TypeScript
//
// My thinking: the weight of a node is nums[i] * (h - depth[i] + 1),
// where depth counts nodes from the root (root depth 1) and h is the
// maximum depth. So I just need every node's depth: build the
// children lists from parent, then walk down from the root in BFS
// order, setting each child's depth to its parent's depth + 1. The
// height is the largest depth, and the answer is the sum of
// nums[i] * (h - depth[i] + 1) over all nodes.
function weightedSum(parent: number[], nums: number[]): number {
    const n = parent.length;
    const children: number[][] = Array.from({length: n}, () => []);
    for (let i = 1; i < n; i++) children[parent[i]].push(i);
    const depth: number[] = new Array(n).fill(0);
    depth[0] = 1;
    const order: number[] = [0];
    for (let i = 0; i < order.length; i++) { const u = order[i]; children[u].forEach(v => depth[v] = depth[u] + 1); order.push(...children[u]); }
    const h = Math.max(...depth);
    let ans = 0;
    for (let j = 0; j < n; j++) ans += nums[j] * (h - depth[j] + 1);
    return ans;
}
