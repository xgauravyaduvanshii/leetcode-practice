// LeetCode 3669. Balanced K-Factor Decomposition — Medium
// https://leetcode.com/problems/balanced-k-factor-decomposition/
// Submission 2208063514 — Accepted, TypeScript (832/832)
//
// My thinking: same idea as the Python version — any split
// into k factors can be reordered, so I search factorizations
// in non-decreasing order and keep the one with the smallest
// max - min. I enumerate n's divisors in sorted order and
// depth-first search: at each level pick the next divisor d
// of the remainder (d at least as large as the previous pick),
// and stop a branch as soon as d * d exceeds the remainder —
// the remaining factors are each at least d, so their product
// would exceed the remainder. When one factor is left it is
// forced to be the remainder itself, provided it is not
// smaller than the previous pick. Every non-decreasing
// factorization is visited exactly once, so the best split
// found is optimal.
function minDifference(n: number, k: number): number[] {
    const small: number[] = [];
    for (let d = 1; d * d <= n; d++) {
        if (n % d === 0) small.push(d);
    }
    const divisors = [...new Set([...small, ...small.map((d) => n / d)])].sort((a, b) => a - b);
    let bestSplit: number[] = [];
    let bestDiff = Number.MAX_SAFE_INTEGER;
    const current: number[] = [];
    const dfs = (remainder: number, start: number, left: number): void => {
        if (left === 1) {
            if (remainder < divisors[start]) return;
            const candidate = [...current, remainder];
            const diff = Math.max(...candidate) - Math.min(...candidate);
            if (diff < bestDiff) {
                bestDiff = diff;
                bestSplit = candidate;
            }
            return;
        }
        for (let index = start; index < divisors.length; index++) {
            const d = divisors[index];
            if (d * d > remainder) break;
            if (remainder % d !== 0) continue;
            current.push(d);
            dfs(Math.floor(remainder / d), index, left - 1);
            current.pop();
        }
    };
    dfs(n, 0, k);
    return bestSplit;
}
