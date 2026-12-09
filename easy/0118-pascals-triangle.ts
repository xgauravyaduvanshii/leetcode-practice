// LeetCode 118. Pascal's Triangle — Easy
// https://leetcode.com/problems/pascals-triangle/
// Submission 2213291355 — Accepted, TypeScript

// My thinking: Each row starts and ends with 1, and every inner value is
// the sum of the two values above it.
function generate(numRows: number): number[][] {
    const triangle: number[][] = [];
    for (let i = 0; i < numRows; i++) {
        const row: number[] = new Array(i + 1).fill(1);
        for (let j = 1; j < i; j++) {
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j];
        }
        triangle.push(row);
    }
    return triangle;
}
