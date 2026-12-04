// LeetCode 4036. Lexicographically Largest String After Pair Transformations — Medium
// https://leetcode.com/problems/lexicographically-largest-string-after-pair-transformations/
// Submission 2209312130 — Accepted, TypeScript
//
// My thinking: merging two equal adjacent letters into the next
// letter is exactly binary carrying — "aa" is 2, "b" is 2, "bb"
// is 4, "c" is 4 — so x copies of 'a' collapse to the binary
// expansion of x: bit k set means one letter chr(97 + k). That
// multiset of letters is fixed no matter how I merge, so the
// lexicographically largest string is just those letters written
// from the highest letter down to 'a'.
function largestString(nums: number[]): string[] {
    const ans: string[] = [];
    for (const x of nums) {
        const chars: string[] = [];
        let rem = x;
        for (let k = 25; k >= 0; k--) {
            const p = 1 << k;
            const c = Math.floor(rem / p);
            if (c > 0) {
                chars.push(String.fromCharCode(97 + k).repeat(c));
                rem -= c * p;
            }
        }
        ans.push(chars.join(""));
    }
    return ans;
};
