// LeetCode 3044. Most Frequent Prime — Medium
// https://leetcode.com/problems/most-frequent-prime/
// Submission 2206397459 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — walk every ray in
// all 8 directions from every cell, count every number over 10 that
// appears, then keep the prime with the highest count, breaking
// ties by the larger number, or -1 when no such prime exists.
function mostFrequentPrime(mat: number[][]): number {
    const m = mat.length, n = mat[0].length;
    const freq = new Map<number, number>();
    const dirs = [[0, 1], [1, 1], [1, 0], [1, -1], [0, -1], [-1, -1], [-1, 0], [-1, 1]];
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            for (const [dr, dc] of dirs) {
                let num = 0, rr = r, cc = c;
                while (rr >= 0 && rr < m && cc >= 0 && cc < n) {
                    num = num * 10 + mat[rr][cc];
                    if (num > 10) freq.set(num, (freq.get(num) || 0) + 1);
                    rr += dr;
                    cc += dc;
                }
            }
        }
    }
    const isPrime = (x: number): boolean => {
        if (x < 2) return false;
        if (x % 2 === 0) return x === 2;
        for (let d = 3; d * d <= x; d += 2) if (x % d === 0) return false;
        return true;
    };
    let best = -1, bestCount = 0;
    for (const [num, cnt] of freq) {
        if (isPrime(num) && (cnt > bestCount || (cnt === bestCount && num > best))) {
            best = num;
            bestCount = cnt;
        }
    }
    return best;
}
