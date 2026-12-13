// LeetCode 3853. Merge Close Characters — Medium
// https://leetcode.com/problems/merge-close-characters/
// Submission 2208736539 — Accepted, TypeScript (1051/1051)
function mergeCharacters(s: string, k: number): string {
    // My thinking: merges always take the pair with the smallest left
    // index, and for that left index the smallest right index, deleting
    // the right character. So I scan from the left for the first
    // character that has an equal character within distance k, delete
    // that nearest equal character to its right, and repeat until a
    // full scan finds no such pair. After deleting at position j, only
    // left indices from j - k onwards can have gained or lost a close
    // partner — a pair further left cannot involve j or anything that
    // moved — so the next scan restarts there instead of from the very
    // beginning, which gives the same result as rescanning from the
    // start every time.
    const chars: string[] = s.split("");
    let start = 0;
    while (true) {
        let merged = false;
        let i = start;
        while (i < chars.length) {
            let j = i + 1;
            const limit = Math.min(i + k, chars.length - 1);
            while (j <= limit && chars[j] !== chars[i]) j++;
            if (j <= limit) {
                chars.splice(j, 1);
                start = Math.max(0, j - k);
                merged = true;
                break;
            }
            i++;
        }
        if (!merged) return chars.join("");
    }
}
