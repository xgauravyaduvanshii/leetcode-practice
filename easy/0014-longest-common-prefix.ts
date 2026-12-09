// LeetCode 14. Longest Common Prefix — Easy
// https://leetcode.com/problems/longest-common-prefix/
// Submission 2213247253 — Accepted, TypeScript

// My thinking: I start with the first string as the candidate prefix and
// shorten it from the end until every other string starts with it, which
// leaves exactly the longest prefix they all share.
function longestCommonPrefix(strs: string[]): string {
    if (strs.length === 0) return '';
    let prefix = strs[0];
    for (let i = 1; i < strs.length; i++) {
        while (!strs[i].startsWith(prefix)) {
            prefix = prefix.slice(0, -1);
            if (prefix === '') return '';
        }
    }
    return prefix;
}
