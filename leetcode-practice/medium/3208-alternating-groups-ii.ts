// LeetCode 3208. Alternating Groups II — Medium
// https://leetcode.com/problems/alternating-groups-ii/
// Submission 2206768603 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — extend the
// circular array by its first k - 1 elements and count windows
// whose alternating run reaches length k.

function numberOfAlternatingGroups(colors: number[], k: number): number {
    const n = colors.length;
    const extended = colors.concat(colors.slice(0, k - 1));
    let count = 0;
    let run = 1;
    for (let i = 1; i < extended.length; i++) {
        if (extended[i] !== extended[i - 1]) {
            run++;
        } else {
            run = 1;
        }
        if (i >= k - 1 && run >= k) {
            count++;
        }
    }
    return count;
};
