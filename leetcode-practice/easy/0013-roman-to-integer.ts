// LeetCode 13. Roman to Integer — Easy
// https://leetcode.com/problems/roman-to-integer/
// Submission 2213245232 — Accepted, TypeScript

// My thinking: I read the symbols left to right; a symbol worth less
// than the one after it (like I before V) is subtracted, and every other
// symbol is added, which handles all the subtractive pairs at once.
function romanToInt(s: string): number {
    const values: Record<string, number> = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };
    let total = 0;
    for (let i = 0; i < s.length; i++) {
        const cur = values[s[i]];
        const next = i + 1 < s.length ? values[s[i + 1]] : 0;
        total += cur < next ? -cur : cur;
    }
    return total;
}
