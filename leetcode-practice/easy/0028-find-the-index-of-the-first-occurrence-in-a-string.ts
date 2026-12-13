// LeetCode 28. Find the Index of the First Occurrence in a String — Easy
// https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
// Submission 2213255253 — Accepted, TypeScript

// My thinking: the task is exactly a substring search, so the built-in
// index lookup gives the first occurrence directly, or -1 when the
// needle never appears.
function strStr(haystack: string, needle: string): number {
    return haystack.indexOf(needle);
}
