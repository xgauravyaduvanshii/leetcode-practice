// LeetCode 58. Length of Last Word — Easy
// https://leetcode.com/problems/length-of-last-word/
// Submission 2213263621 — Accepted, TypeScript

// My thinking: Trim trailing spaces, then count back from the end until
// the first space.
function lengthOfLastWord(s: string): number {
    let end = s.length - 1;
    while (end >= 0 && s[end] === " ") {
        end--;
    }
    let start = end;
    while (start >= 0 && s[start] !== " ") {
        start--;
    }
    return end - start;
}
