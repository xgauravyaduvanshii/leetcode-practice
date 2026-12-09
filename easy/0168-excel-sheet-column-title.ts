// LeetCode 168. Excel Sheet Column Title — Easy
// https://leetcode.com/problems/excel-sheet-column-title/
// Submission 2213310402 — Accepted, TypeScript

// My thinking: Like base-26 but 1-based, so subtract 1 before each
// division to make A = 0.
function convertToTitle(columnNumber: number): string {
    let result = "";
    while (columnNumber > 0) {
        columnNumber--;
        result = String.fromCharCode(65 + (columnNumber % 26)) + result;
        columnNumber = Math.floor(columnNumber / 26);
    }
    return result;
}
