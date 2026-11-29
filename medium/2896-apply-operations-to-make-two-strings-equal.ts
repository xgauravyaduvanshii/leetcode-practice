// LeetCode 2896. Apply Operations to Make Two Strings Equal — Medium
// https://leetcode.com/problems/apply-operations-to-make-two-strings-equal/
// Submission 2205984639 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — only the
// differing positions matter, an odd count is impossible, and each
// pair costs min(x, distance). The cheapest pairing can nest, so I
// walk the differences left to right keeping how many are still
// unmatched and whether the last one is still open to pair with
// the next at the distance price; leftovers pair up at x each.
function minOperations(s1: string, s2: string, x: number): number {
    const diff: number[] = [];
    for (let i = 0; i < s1.length; i++) {
        if (s1[i] !== s2[i]) diff.push(i);
    }
    const m = diff.length;
    if (m % 2 === 1) return -1;
    if (m === 0) return 0;
    const INF = 1e15;
    let cur: number[][] = Array.from({ length: m + 1 }, () => [INF, INF]);
    cur[0][0] = 0;
    for (let i = 0; i < m; i++) {
        const nxt: number[][] = Array.from({ length: m + 1 }, () => [INF, INF]);
        for (let k = 0; k <= i; k++) {
            for (let b = 0; b <= 1; b++) {
                const val = cur[k][b];
                if (val === INF) continue;
                nxt[k + 1][1] = Math.min(nxt[k + 1][1], val);
                if (k >= 1 && (b === 0 || k >= 2)) {
                    nxt[k - 1][0] = Math.min(nxt[k - 1][0], val + x);
                }
                if (b === 1 && i >= 1) {
                    nxt[k - 1][0] = Math.min(nxt[k - 1][0], val + Math.min(x, diff[i] - diff[i - 1]));
                }
            }
        }
        cur = nxt;
    }
    let ans = INF;
    for (let k = 0; k <= m; k++) {
        for (let b = 0; b <= 1; b++) {
            if (cur[k][b] !== INF) {
                ans = Math.min(ans, cur[k][b] + (k / 2) * x);
            }
        }
    }
    return ans;
}
