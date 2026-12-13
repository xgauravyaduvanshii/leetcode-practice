// LeetCode 3890. Integers With Multiple Sum of Two Cubes — Medium
// https://leetcode.com/problems/integers-with-multiple-sum-of-two-cubes/
// Submission 2208871384 — Accepted, TypeScript (653/653)
//
// My thinking: same idea as the Python version — any cube in
// a representation is at most n, so a and b are both at most
// the cube root of n (about 1000 when n is 10^9), which keeps
// the number of pairs small. I list every cube up to n, then
// enumerate every pair a <= b, count each sum a^3 + b^3, and
// stop the inner loop early once the sum passes n since the
// cubes are increasing. Sums reached by at least two distinct
// pairs are good, and sorting them gives the answer.

function findGoodIntegers(n: number): number[] {
    const cubes: number[] = [];
    for (let a = 1; a * a * a <= n; a++) cubes.push(a * a * a);
    const counts = new Map<number, number>();
    for (let i = 0; i < cubes.length; i++) {
        for (let j = i; j < cubes.length; j++) {
            const s = cubes[i] + cubes[j];
            if (s > n) break;
            counts.set(s, (counts.get(s) ?? 0) + 1);
        }
    }
    const good: number[] = [];
    for (const [x, c] of counts) if (c >= 2) good.push(x);
    return good.sort((a, b) => a - b);
}
