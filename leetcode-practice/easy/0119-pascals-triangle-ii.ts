// LeetCode 119. Pascal's Triangle II — Easy
// https://leetcode.com/problems/pascals-triangle-ii/
// Submission 2213293889 — Accepted, TypeScript

// My thinking: Build the row in place from right to left so each update
// still reads the previous row's values.
function getRow(rowIndex: number): number[] {
    const row: number[] = new Array(rowIndex + 1).fill(1);
    for (let i = 2; i <= rowIndex; i++) {
        for (let j = i - 1; j > 0; j--) {
            row[j] += row[j - 1];
        }
    }
    return row;
}
