// LeetCode 3732. Maximum Product of Three Elements After One Replacement — Medium
// https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
// Submission 2208211224 — Accepted, TypeScript (821/821)
//
// My thinking: same idea as the Python version — take the
// two elements with the largest absolute values, a and b.
// Replacing an element outside that pair with +100000 when
// a * b is positive, or -100000 when it is negative, gives
// the triple 100000 * |a| * |b|. No other triple can beat
// it: one not using the replacement has a third factor of
// at most 100000 in absolute value and its other two factors
// are at most |a| and |b|, and one using the replacement
// with a smaller pair is smaller too. The answer is
// 100000 * |a| * |b|, at most 10^15, exactly representable
// as a number. O(n log n) time, O(n) extra space.
function maxProduct(nums: number[]): number {
    const byAbs = [...nums].sort((a, b) => Math.abs(b) - Math.abs(a));
    const a = byAbs[0];
    const b = byAbs[1];
    return 100000 * Math.abs(a) * Math.abs(b);
};
