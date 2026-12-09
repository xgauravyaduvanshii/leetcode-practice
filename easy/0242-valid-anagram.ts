// LeetCode 242. Valid Anagram — Easy
// https://leetcode.com/problems/valid-anagram/
// Submission 2213352581 — Accepted, TypeScript

// My thinking: Count how many times each letter appears in the first
// string, then subtract the second string's letters and check that every
// count returns to zero.
function isAnagram(s: string, t: string): boolean {
    if (s.length !== t.length) {
        return false;
    }
    const counts = new Map<string, number>();
    for (const ch of s) {
        counts.set(ch, (counts.get(ch) ?? 0) + 1);
    }
    for (const ch of t) {
        if (!counts.has(ch)) {
            return false;
        }
        const remaining = counts.get(ch)! - 1;
        if (remaining === 0) {
            counts.delete(ch);
        } else {
            counts.set(ch, remaining);
        }
    }
    return counts.size === 0;
}
