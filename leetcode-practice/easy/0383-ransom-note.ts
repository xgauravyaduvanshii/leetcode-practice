// LeetCode 383. Ransom Note — Easy
// https://leetcode.com/problems/ransom-note/
// Submission 2213392331 — Accepted, TypeScript

// My thinking: Count the letters available in the magazine, then use up
// one count per letter of the ransom note and fail as soon as a needed
// letter runs out.
function canConstruct(ransomNote: string, magazine: string): boolean {
    const counts = new Map<string, number>();
    for (const ch of magazine) {
        counts.set(ch, (counts.get(ch) ?? 0) + 1);
    }
    for (const ch of ransomNote) {
        const c = counts.get(ch) ?? 0;
        if (c === 0) {
            return false;
        }
        counts.set(ch, c - 1);
    }
    return true;
}
