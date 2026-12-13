// LeetCode 205. Isomorphic Strings — Easy
// https://leetcode.com/problems/isomorphic-strings/
// Submission 2213325670 — Accepted, TypeScript

// My thinking: Map each character of the first string to the matching
// character of the second and back, rejecting any pair that contradicts
// an earlier mapping.
function isIsomorphic(s: string, t: string): boolean {
    const mapST = new Map<string, string>();
    const mapTS = new Map<string, string>();
    for (let i = 0; i < s.length; i++) {
        const a = s[i];
        const b = t[i];
        if (mapST.has(a) && mapST.get(a) !== b) {
            return false;
        }
        if (mapTS.has(b) && mapTS.get(b) !== a) {
            return false;
        }
        mapST.set(a, b);
        mapTS.set(b, a);
    }
    return true;
}
