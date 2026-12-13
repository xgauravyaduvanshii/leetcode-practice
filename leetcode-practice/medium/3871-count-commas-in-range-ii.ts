// LeetCode 3871. Count Commas in Range II — Medium
// https://leetcode.com/problems/count-commas-in-range-ii/
// Submission 2208834660 — Accepted, TypeScript (1100/1100)
//
// My thinking: a number with 4 to 6 digits carries 1 comma, 7 to 9
// digits carry 2, 10 to 12 carry 3, and so on — the comma count is
// (digits - 1) // 3. I walk the digit-length groups from 1 upwards,
// count how many numbers of that group fall inside [1, n], and add
// group size times its comma count.
function countCommas(n: number): number {
    let total = 0;
    let digits = 1;
    let start = 1;
    while (start <= n) {
        const end = Math.min(n, start * 10 - 1);
        const commas = Math.floor((digits - 1) / 3);
        total += (end - start + 1) * commas;
        start *= 10;
        digits += 1;
    }
    return total;
}
