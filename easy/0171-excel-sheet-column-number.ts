// LeetCode 171. Excel Sheet Column Number — Easy
// https://leetcode.com/problems/excel-sheet-column-number/
// Submission 2213315557 — Accepted, TypeScript

// My thinking: Read the title left to right like a base-26 number, where
// A = 1 and Z = 26.
function titleToNumber(columnTitle: string): number {
    let result = 0;
    for (const ch of columnTitle) {
        result = result * 26 + (ch.charCodeAt(0) - 64);
    }
    return result;
}
