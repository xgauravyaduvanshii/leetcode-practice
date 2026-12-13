// 3315. Construct the Minimum Bitwise Array II (Medium)
// https://leetcode.com/problems/construct-the-minimum-bitwise-array-ii/
// Submission 2207103058 -- Accepted, Java

class Solution {
    public int[] minBitwiseArray(List<Integer> nums) {
        // My thinking:
        // Adding 1 to ans flips its trailing ones to zero and its lowest
        // zero bit to one, so ans | (ans + 1) is just ans with its lowest
        // zero bit set. That means num must be ans with one bit cleared:
        // the cleared bit k has to be 1 in num, and every bit below k in
        // num has to be 1 too (so that k really is the lowest zero bit
        // of ans). To make ans as small as possible I clear the highest
        // such bit, which is one below the run of trailing ones in num;
        // if num is even it has no trailing ones and the answer is -1.
        int[] ans = new int[nums.size()];
        for (int i = 0; i < nums.size(); i++) {
            int num = nums.get(i);
            int trailingOnes = 0;
            int x = num;
            while ((x & 1) == 1) {
                trailingOnes++;
                x >>= 1;
            }
            if (trailingOnes == 0) {
                ans[i] = -1;
            } else {
                ans[i] = num - (1 << (trailingOnes - 1));
            }
        }
        return ans;
    }
}
