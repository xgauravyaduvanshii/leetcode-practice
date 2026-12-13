// LeetCode 3937. Minimum Operations to Make Array Modulo Alternating I — Medium
// https://leetcode.com/problems/minimum-operations-to-make-array-modulo-alternating-i/
// Submission 2208911932 — Accepted, Java (655/655 testcases)
//
// My thinking: same idea as the Python version — changing an
// element by 1 moves its residue by 1 modulo k, so turning a
// residue r into a target residue t costs the circular distance
// between them, the cheaper of walking forward from r to t or
// backward. Even and odd positions are independent once the two
// target residues x and y are fixed, so I first add up, for every
// residue t, what all the even positions would cost to reach t
// and what all the odd positions would cost, then I try every pair
// of distinct residues (x, y) and keep the cheapest
// evenCost[x] + oddCost[y]. With k at most 100 that is
// 100 * 100 pairs, each answered in constant time from the two
// precomputed tables.
class Solution {
    public int minOperations(int[] nums, int k) {
        int[] evenCost = new int[k];
        int[] oddCost = new int[k];
        for (int i = 0; i < nums.length; i++) {
            int r = nums[i] % k;
            for (int t = 0; t < k; t++) {
                int d = (r - t) % k;
                if (d < 0) d += k;
                d = Math.min(d, k - d);
                if (i % 2 == 0) evenCost[t] += d;
                else oddCost[t] += d;
            }
        }
        int best = Integer.MAX_VALUE;
        for (int x = 0; x < k; x++) {
            for (int y = 0; y < k; y++) {
                if (x != y) best = Math.min(best, evenCost[x] + oddCost[y]);
            }
        }
        return best;
    }
}
