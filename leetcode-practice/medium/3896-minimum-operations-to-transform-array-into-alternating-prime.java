// LeetCode 3896. Minimum Operations to Transform Array into Alternating Prime — Medium
// https://leetcode.com/problems/minimum-operations-to-transform-array-into-alternating-prime/
// Submission 2208881962 — Accepted, Java (530/530 testcases)
//
// My thinking: every position is independent, because an operation
// only ever touches one element and the target for each index is fixed
// by its parity. An even index must become prime, so I raise it to the
// next prime at or above it — a sieve up to 200,000 gives me that
// directly, and the bound is safe because the largest input is 100,000
// and the next prime above it is 100,003. An odd index must become
// non-prime: 1 and any composite are already fine at zero cost, the
// prime 2 has to climb to 4 (cost 2, since 3 is prime too), and any
// other prime just needs one step up to the even number right above
// it, which is composite. Adding the per-position costs gives the
// minimum, since no choice at one index can help another.
class Solution {
    private static final int LIMIT = 200000;
    private static final boolean[] IS_PRIME = sieve();
    private static final int[] NEXT_PRIME = nextPrime();

    private static boolean[] sieve() {
        boolean[] isPrime = new boolean[LIMIT + 1];
        java.util.Arrays.fill(isPrime, true);
        isPrime[0] = isPrime[1] = false;
        for (int p = 2; p * p <= LIMIT; p++) {
            if (isPrime[p]) {
                for (int m = p * p; m <= LIMIT; m += p) {
                    isPrime[m] = false;
                }
            }
        }
        return isPrime;
    }

    private static int[] nextPrime() {
        int[] next = new int[LIMIT + 2];
        int nxt = LIMIT + 1;
        for (int x = LIMIT; x >= 0; x--) {
            if (IS_PRIME[x]) {
                nxt = x;
            }
            next[x] = nxt;
        }
        return next;
    }

    public int minOperations(int[] nums) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            if (i % 2 == 0) {
                total += NEXT_PRIME[x] - x;
            } else if (x == 1 || !IS_PRIME[x]) {
                // Already non-prime: nothing to do.
            } else if (x == 2) {
                // 2 -> 3 is still prime, so climb to 4.
                total += 2;
            } else {
                // Any other prime: x + 1 is even and above 2, so composite.
                total += 1;
            }
        }
        return total;
    }
}
