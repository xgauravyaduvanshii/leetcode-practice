// LeetCode 506. Relative Ranks — Easy
// https://leetcode.com/problems/relative-ranks/
// Submission 2213550229 — Accepted, TypeScript

// My thinking: I sort the athletes by score, biggest first, and remember
// each one's original position. Then the first three get Gold, Silver and
// Bronze, and everyone else just gets their rank number.
function findRelativeRanks(score: number[]): string[] {
    const order = score.map((_, i) => i).sort((a, b) => score[b] - score[a]);
    const result: string[] = new Array(score.length);
    for (let rank = 0; rank < order.length; rank++) {
        const idx = order[rank];
        if (rank === 0) {
            result[idx] = "Gold Medal";
        } else if (rank === 1) {
            result[idx] = "Silver Medal";
        } else if (rank === 2) {
            result[idx] = "Bronze Medal";
        } else {
            result[idx] = String(rank + 1);
        }
    }
    return result;
}
