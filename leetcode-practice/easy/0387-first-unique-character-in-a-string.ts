// LeetCode 387. First Unique Character in a String — Easy
// https://leetcode.com/problems/first-unique-character-in-a-string/
// Submission 2213395194 — Accepted, TypeScript

// My thinking: Count every character first, then scan the string once
// more and return the index of the first character whose count is exactly
// one.
function firstUniqChar(s: string): number {
    const counts = new Map<string, number>();
    for (const ch of s) {
        counts.set(ch, (counts.get(ch) ?? 0) + 1);
    }
    for (let i = 0; i < s.length; i++) {
        if (counts.get(s[i]) === 1) {
            return i;
        }
    }
    return -1;
}
