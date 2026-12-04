// LeetCode 4049. Count Values With Equally Spaced Occurrences II — Medium
// https://leetcode.com/problems/count-values-with-equally-spaced-occurrences-ii/
// Submission 2209323578 — Accepted, Java
//
// My thinking: same idea as the Python version — a value is special
// when it appears at least three times and all its occurrence indices
// form an arithmetic progression. I collect the index list for every
// distinct value in one pass, then for each list with three or more
// entries I take the gap between the first two indices and check that
// every later gap is the same — if so, that value counts once.
import java.util.*;

class Solution {
    public int countSpecialIntegers(int[] nums) {
        Map<Integer, List<Integer>> pos = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            pos.computeIfAbsent(nums[i], k -> new ArrayList<>()).add(i);
        }
        int ans = 0;
        for (List<Integer> idx : pos.values()) {
            if (idx.size() >= 3) {
                int d = idx.get(1) - idx.get(0);
                boolean ok = true;
                for (int j = 2; j < idx.size(); j++) {
                    if (idx.get(j) - idx.get(j - 1) != d) {
                        ok = false;
                        break;
                    }
                }
                if (ok) ans++;
            }
        }
        return ans;
    }
}
