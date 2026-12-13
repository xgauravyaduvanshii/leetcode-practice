// LeetCode 482. License Key Formatting — Easy
// https://leetcode.com/problems/license-key-formatting/
// Submission 2213432197 — Accepted, TypeScript

// My thinking: Strip the dashes and uppercase everything, then rebuild
// the key from the end in groups of k so the first group may be shorter.
function licenseKeyFormatting(s: string, k: number): string {
    const cleaned = s.replace(/-/g, "").toUpperCase();
    const parts: string[] = [];
    for (let i = cleaned.length; i > 0; i -= k) {
        parts.push(cleaned.slice(Math.max(0, i - k), i));
    }
    return parts.reverse().join("-");
}
