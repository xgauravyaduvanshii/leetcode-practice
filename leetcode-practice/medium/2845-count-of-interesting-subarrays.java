// LeetCode 2845. Count of Interesting Subarrays — Medium
// https://leetcode.com/problems/count-of-interesting-subarrays/
// Submission 2205356173 — Accepted, Java
//
// My thinking: same idea as the Python version — prefix
// counts of "interesting" elements, and for each new
// prefix value count the earlier prefixes whose residue
// makes the difference congruent to k modulo modulo. The
// needed residue is normalised with + modulo because Java's
// % keeps the sign of the dividend.
import java.util.HashMap;
import java.util.Map;

class Solution {
    public long countInterestingSubarrays(List<Integer> nums, int modulo, int k) {
        Map<Integer, Long> freq = new HashMap<>();
        freq.put(0, 1L);
        int pref = 0;
        long ans = 0;
        for (int v : nums) {
            if (v % modulo == k) pref++;
            int need = (pref - k + modulo) % modulo;
            ans += freq.getOrDefault(need, 0L);
            freq.merge(pref % modulo, 1L, Long::sum);
        }
        return ans;
    }
}
