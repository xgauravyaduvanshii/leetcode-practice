// LeetCode 3443. Maximum Manhattan Distance After K Changes — Medium
// https://leetcode.com/problems/maximum-manhattan-distance-after-k-changes/
// Submission 2207387368 — Accepted, TypeScript

// My thinking: same idea as the Python version — walk the string one
// step at a time and look at every prefix, because the answer is the
// best distance reached at any moment, not just at the end. For a
// prefix, the distance without any changes is |E - W| + |N - S|.
// Each change can raise that distance by at most 2 — flip a step that
// fights the dominant direction into one that helps it — and the
// distance can never exceed the prefix length, so the best this prefix
// can do is min(length, raw distance + 2 * k). Take the maximum over
// all prefixes. One pass, O(n) time and O(1) space.
function maxDistance(s: string, k: number): number {
    let n = 0, sCount = 0, e = 0, w = 0;
    let best = 0;
    for (let i = 0; i < s.length; i++) {
        const ch = s[i];
        if (ch === "N") n++;
        else if (ch === "S") sCount++;
        else if (ch === "E") e++;
        else w++;
        const raw = Math.abs(e - w) + Math.abs(n - sCount);
        best = Math.max(best, Math.min(i + 1, raw + 2 * k));
    }
    return best;
}
