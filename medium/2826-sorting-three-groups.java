// LeetCode 2826. Sorting Three Groups — Medium
// https://leetcode.com/problems/sorting-three-groups/
// Submission 2205332941 — Accepted, Java
//
// My thinking: same idea as the Python version — keep the
// longest subsequence of the form 1s then 2s then 3s, and
// remove everything else. A 3 can extend a subsequence
// ending in 1s, 2s or 3s, so its update takes the max of
// all three; the answer uses the best of the three states,
// since the longest subsequence may end in 1s or 2s.
class Solution {
    public int minimumOperations(List<Integer> nums) {
        int a = 0, b = 0, c = 0;
        for (int x : nums) {
            if (x == 1) {
                a += 1;
            } else if (x == 2) {
                b = Math.max(b + 1, a + 1);
            } else {
                c = Math.max(c + 1, Math.max(b + 1, a + 1));
            }
        }
        return nums.size() - Math.max(a, Math.max(b, c));
    }
}
