// LeetCode 459. Repeated Substring Pattern — Easy
// https://leetcode.com/problems/repeated-substring-pattern/
// Submission 2213425708 — Accepted, TypeScript

// My thinking: If the string is made of repeats of a smaller block, that
// block also appears inside the doubled string with its first and last
// characters removed.
function repeatedSubstringPattern(s: string): boolean {
    const doubled = s + s;
    return doubled.slice(1, -1).includes(s);
}
