// LeetCode 38. Count and Say — Easy
// https://leetcode.com/problems/count-and-say/
// Submission 2213262284 — Accepted, TypeScript

// My thinking: Start from "1" and rebuild the string n - 1 times,
// counting each run of equal digits and writing count then digit.
function countAndSay(n: number): string {
    let current = "1";
    for (let i = 1; i < n; i++) {
        let next = "";
        let count = 1;
        for (let j = 1; j <= current.length; j++) {
            if (j < current.length && current[j] === current[j - 1]) {
                count++;
            } else {
                next += count + current[j - 1];
                count = 1;
            }
        }
        current = next;
    }
    return current;
}
