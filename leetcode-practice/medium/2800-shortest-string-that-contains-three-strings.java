// LeetCode 2800. Shortest String That Contains Three Strings — Medium
// https://leetcode.com/problems/shortest-string-that-contains-three-strings/
// Submission 2205299385 — Accepted, Java
//
// My thinking: same idea as the Python version — merge two
// strings on their longest suffix/prefix overlap (or keep the
// one that already contains the other), try all six orders,
// and keep the shortest result, breaking ties
// lexicographically.
import java.util.Arrays;
import java.util.List;

class Solution {
    private String merge(String x, String y) {
        if (x.contains(y)) return x;
        if (y.contains(x)) return y;
        int max = Math.min(x.length(), y.length());
        for (int k = max; k > 0; k--) {
            if (x.substring(x.length() - k).equals(y.substring(0, k))) {
                return x + y.substring(k);
            }
        }
        return x + y;
    }

    public String minimumString(String a, String b, String c) {
        List<String[]> orders = Arrays.asList(
            new String[]{a, b, c}, new String[]{a, c, b},
            new String[]{b, a, c}, new String[]{b, c, a},
            new String[]{c, a, b}, new String[]{c, b, a});
        String best = null;
        for (String[] o : orders) {
            String s = merge(merge(o[0], o[1]), o[2]);
            if (best == null || s.length() < best.length()
                    || (s.length() == best.length() && s.compareTo(best) < 0)) {
                best = s;
            }
        }
        return best;
    }
}
