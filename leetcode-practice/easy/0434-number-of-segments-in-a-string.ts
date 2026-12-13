// LeetCode 434. Number of Segments in a String — Easy
// https://leetcode.com/problems/number-of-segments-in-a-string/
// Submission 2213417548 — Accepted, TypeScript

// My thinking: A segment starts at every non-space character that is
// either at the start of the string or preceded by a space, so counting
// those starts gives the answer.
function countSegments(s: string): number {
    let count = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] !== " " && (i === 0 || s[i - 1] === " ")) {
            count++;
        }
    }
    return count;
}
