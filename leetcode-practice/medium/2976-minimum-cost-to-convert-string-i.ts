// LeetCode 2976. Minimum Cost to Convert String I — Medium
// https://leetcode.com/problems/minimum-cost-to-convert-string-i/
// Submission 2206260119 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — converting one
// letter to another can go through intermediate letters, so the
// cheapest price for every letter pair is a shortest path in a
// 26-node graph. I run Floyd-Warshall over the 26 letters once,
// then each position of the string costs the cheapest price from
// its source letter to its target letter; if any letter pair has
// no path, the whole conversion is impossible and I return -1.
function minimumCost(source: string, target: string, original: string[], changed: string[], cost: number[]): number {
    const INF = 1e18;
    const dist: number[][] = Array.from({ length: 26 }, () => Array(26).fill(INF));
    for (let i = 0; i < 26; i++) dist[i][i] = 0;
    for (let i = 0; i < original.length; i++) {
        const u = original[i].charCodeAt(0) - 97;
        const v = changed[i].charCodeAt(0) - 97;
        dist[u][v] = Math.min(dist[u][v], cost[i]);
    }
    for (let k = 0; k < 26; k++)
        for (let i = 0; i < 26; i++)
            for (let j = 0; j < 26; j++) {
                const nd = dist[i][k] + dist[k][j];
                if (nd < dist[i][j]) dist[i][j] = nd;
            }
    let total = 0;
    for (let i = 0; i < source.length; i++) {
        if (source[i] === target[i]) continue;
        const d = dist[source.charCodeAt(i) - 97][target.charCodeAt(i) - 97];
        if (d >= INF) return -1;
        total += d;
    }
    return total;
}
