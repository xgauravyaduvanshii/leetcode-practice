// LeetCode 3877. Minimum Removals to Achieve Target XOR — Medium
// https://leetcode.com/problems/minimum-removals-to-achieve-target-xor/
// Submission 2208857817 — Accepted, Java (1049/1049)
//
// My thinking: let total be the XOR of all the numbers. If the removed
// elements XOR to some value r, the remaining elements XOR to total ^ r,
// so I need total ^ r == target, which means the removed elements must
// XOR to exactly total ^ target. That turns the problem into: pick the
// fewest elements whose XOR is a fixed value. I track, for every XOR
// value reachable so far, the smallest number of elements that produce
// it — a map from XOR value to minimum removals. Each number is either
// skipped or taken (XORed in, costing one more removal). Every number
// is below 2^14, so there are at most 16384 reachable XOR values and
// the table stays small. If the needed XOR is never reached, the answer
// is -1.
import java.util.HashMap;
import java.util.Map;

class Solution {
    public int minRemovals(int[] nums, int target) {
        int total = 0;
        for (int x : nums) total ^= x;
        int need = total ^ target;

        // dp.get(value): fewest removed elements whose XOR is value.
        Map<Integer, Integer> dp = new HashMap<>();
        dp.put(0, 0);
        for (int x : nums) {
            Map<Integer, Integer> next = new HashMap<>(dp);
            for (Map.Entry<Integer, Integer> entry : dp.entrySet()) {
                int value = entry.getKey() ^ x;
                int count = entry.getValue() + 1;
                next.put(value, Math.min(next.getOrDefault(value, nums.length + 1), count));
            }
            dp = next;
        }
        return dp.getOrDefault(need, -1);
    }
}
