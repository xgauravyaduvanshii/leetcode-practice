// LeetCode 455. Assign Cookies — Easy
// https://leetcode.com/problems/assign-cookies/
// Submission 2213424529 — Accepted, TypeScript

// My thinking: Sort both the greed factors and the cookie sizes, then hand
// each smallest cookie that satisfies a child to the least greedy
// remaining child.
function findContentChildren(g: number[], s: number[]): number {
    g.sort((a, b) => a - b);
    s.sort((a, b) => a - b);
    let i = 0;
    let j = 0;
    let count = 0;
    while (i < g.length && j < s.length) {
        if (s[j] >= g[i]) {
            count++;
            i++;
        }
        j++;
    }
    return count;
}
