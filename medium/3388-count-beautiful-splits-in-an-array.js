// LeetCode 3388. Count Beautiful Splits in an Array — Medium
// https://leetcode.com/problems/count-beautiful-splits-in-an-array/
// Submission 2207285220 — Accepted, JavaScript
//
// My thinking: a split is fixed by i (end of nums1) and j (end of nums2).
// There are two ways it can be beautiful: (A) nums1 is a prefix of nums2,
// or (B) nums2 is a prefix of nums3. I count the splits satisfying each
// condition and use inclusion-exclusion: |A| + |B| - |A and B|. For (A),
// once i works, every j from 2i+1 to n-2 works, so that is a whole range,
// not one split. For (B) I walk s = start of nums2 and t = start of nums3
// and compare the two blocks of length t-s (also needing t + (t-s) <= n,
// so the third part is at least as long as the second).
//
// The overlap trap: the overlap must only be subtracted for splits where
// BOTH conditions hold. Subtracting it for every split satisfying (B),
// even when (A) fails for that i, undercounts — that was the Wrong Answer
// in the earlier Python attempt (submission 2207280849). So I only count
// the overlap when aOk[i] is true and j is inside (A)'s range (t >= 2s).

/**
 * @param {number[]} nums
 * @return {number}
 */
var beautifulSplits = function(nums) {
    const n = nums.length;
    // equal(s, t, d): nums[s..s+d-1] == nums[t..t+d-1], checked element
    // by element with an early exit on the first mismatch.
    function equal(s, t, d) {
        for (let i = 0; i < d; i++) {
            if (nums[s + i] !== nums[t + i]) return false;
        }
        return true;
    }

    // Condition (A): nums1 is a prefix of nums2.
    const aOk = new Array(n).fill(false);
    let countA = 0;
    for (let i = 0; i < n; i++) {
        // nums1 = nums[0..i]; it must fit inside nums2, i.e. 2i+2 <= n.
        if (2 * i + 2 <= n && equal(0, i + 1, i + 1)) {
            aOk[i] = true;
            // j runs from 2i+1 (so len2 >= len1) up to n-2.
            countA += Math.max(0, n - 2 * i - 2);
        }
    }

    // Condition (B): nums2 is a prefix of nums3. s = start of nums2,
    // t = start of nums3, d = t - s = len(nums2).
    let countB = 0;
    let countAB = 0;
    for (let s = 1; s < n - 1; s++) {
        const top = Math.min(n - 1, Math.floor((n + s) / 2)); // t + d <= n
        for (let t = s + 1; t <= top; t++) {
            const d = t - s;
            if (equal(s, t, d)) {
                countB++;
                // Overlap: only when (A) also holds for i = s-1,
                // which needs j >= 2i+1, i.e. t >= 2s.
                if (aOk[s - 1] && t >= 2 * s) countAB++;
            }
        }
    }
    return countA + countB - countAB;
};
