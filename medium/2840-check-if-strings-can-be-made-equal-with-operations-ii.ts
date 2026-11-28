// LeetCode 2840. Check if Strings Can be Made Equal With Operations II — Medium
// https://leetcode.com/problems/check-if-strings-can-be-made-equal-with-operations-ii/
// Submission 2205349675 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — swaps
// only happen within the same parity, so the sorted
// characters at even positions and at odd positions must
// match separately.
function checkStrings(s1: string, s2: string): boolean {
    const even = (s: string) => [...s].filter((_, i) => i % 2 === 0).sort().join("");
    const odd = (s: string) => [...s].filter((_, i) => i % 2 === 1).sort().join("");
    return even(s1) === even(s2) && odd(s1) === odd(s2);
}
