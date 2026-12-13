// LeetCode 3800. Minimum Cost to Make Two Binary Strings Equal — Medium
// https://leetcode.com/problems/minimum-cost-to-make-two-binary-strings-equal/
// Submission 2208559014 — Accepted, TypeScript (783/783)
//
// My thinking: only the mismatched positions matter. Count a = the
// positions where s has '0' and t has '1', and b = the reverse. Pair
// up min(a, b) of them: each pair is fixed by one swap inside a
// string, or by two flips — take the cheaper. The leftover |a - b|
// mismatches all point the same way; two of them are fixed by one
// cross swap plus one swap, or by two flips — again the cheaper.
// A single leftover mismatch needs one flip.
function minimumCost(s: string, t: string, flipCost: number, swapCost: number, crossCost: number): number {
    let a = 0;
    let b = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] === '0' && t[i] === '1') a++;
        else if (s[i] === '1' && t[i] === '0') b++;
    }
    const p = Math.min(a, b);
    let ans = p * Math.min(swapCost, 2 * flipCost);
    a -= p;
    b -= p;
    const r = Math.abs(a - b);
    ans += Math.floor(r / 2) * Math.min(crossCost + swapCost, 2 * flipCost);
    if (r % 2 === 1) ans += flipCost;
    return ans;
}
