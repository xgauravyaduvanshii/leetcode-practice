// LeetCode 3527. Find the Most Common Response — Medium
// https://leetcode.com/problems/find-the-most-common-response/
// Submission 2207675276 — Accepted, Java (783/783)
//
// My thinking: same idea as the Python version — a response counts at
// most once per day, so put each day's list in a set first and count
// how many days each response appears in. Then pick the response with
// the highest count, breaking ties by the lexicographically smallest
// string: a single pass over the counts with "larger count wins, equal
// count takes the smaller word" does both at once.
import java.util.*;

class Solution {
    public String findCommonResponse(List<List<String>> responses) {
        Map<String, Integer> counts = new HashMap<>();
        for (List<String> day : responses) {
            for (String r : new HashSet<>(day)) {
                counts.put(r, counts.getOrDefault(r, 0) + 1);
            }
        }
        String best = null;
        int bestCount = -1;
        for (Map.Entry<String, Integer> e : counts.entrySet()) {
            if (e.getValue() > bestCount
                    || (e.getValue() == bestCount && e.getKey().compareTo(best) < 0)) {
                best = e.getKey();
                bestCount = e.getValue();
            }
        }
        return best;
    }
}
