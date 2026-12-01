// LeetCode 3243. Shortest Distance After Road Addition Queries I — Medium
// https://leetcode.com/problems/shortest-distance-after-road-addition-queries-i/
// Submission 2206948895 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — after each new
// road, run a BFS from city 0 on the grown graph and record the
// distance to city n - 1. A plain array used as a queue with a
// head index keeps the BFS linear.

/**
 * @param {number} n
 * @param {number[][]} queries
 * @return {number[]}
 */
var shortestDistanceAfterQueries = function(n, queries) {
    const adj = Array.from({length: n}, () => []);
    for (let i = 0; i < n - 1; i++) adj[i].push(i + 1);
    const ans = [];
    for (const [u, v] of queries) {
        adj[u].push(v);
        const dist = new Array(n).fill(-1);
        dist[0] = 0;
        const q = [0];
        let head = 0;
        while (head < q.length) {
            const x = q[head++];
            if (x === n - 1) break;
            for (const y of adj[x]) {
                if (dist[y] === -1) {
                    dist[y] = dist[x] + 1;
                    q.push(y);
                }
            }
        }
        ans.push(dist[n - 1]);
    }
    return ans;
};
