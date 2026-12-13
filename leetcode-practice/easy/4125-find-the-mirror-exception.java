// LeetCode 4125. Find the Mirror Exception — Easy
// https://leetcode.com/problems/find-the-mirror-exception/
// Submission 2209669826 — Accepted, Java (980/980 testcases)
//
// My thinking: same idea as the Python version — I put every value
// in a set, then scan the array in order and return the first value
// whose digit-reversal is missing from the set. The reversal here
// is built digit by digit, which drops leading zeros naturally, and
// if every reversal is present there is no exception.
import java.util.HashSet;
import java.util.Set;

class Solution {
    public int findMirrorException(int[] nums) {
        Set<Integer> present = new HashSet<>();
        for (int value : nums) {
            present.add(value);
        }
        for (int value : nums) {
            int reversed = 0;
            int remaining = value;
            while (remaining > 0) {
                reversed = reversed * 10 + remaining % 10;
                remaining /= 10;
            }
            if (!present.contains(reversed)) {
                return value;
            }
        }
        return -1;
    }
}
