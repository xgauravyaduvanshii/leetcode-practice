// LeetCode 3961. Maximize Sum of Device Ratings — Medium
// https://leetcode.com/problems/maximize-sum-of-device-ratings/
// Submission 2208989606 — Accepted, Java (504/504 testcases)
//
// My thinking: same idea as the Python version — for each device I
// note its smallest unit mn1 and its second smallest mn2. With no
// transfers the answer is the sum of the mn1s. Using a device as
// a source gains mn2 - mn1 (a single-unit device gets a gain of
// -1, so it is never a gainful source), and its smallest unit is
// sent to one destination device. Grouping the gains by mn1 value,
// H(t) = t + (gains of devices whose mn1 is at least t) is the
// best total when the destination ends up rated t, and a prefix
// maximum over t lets me try every device as the destination,
// correcting for the destination's own gain when it is itself a
// source.
import java.util.*;

class Solution {
    public long maxRatings(int[][] units) {
        int m = units.length;
        long[] a = new long[m];
        long[] g = new long[m];
        long total = 0;
        for (int i = 0; i < m; i++) {
            int mn1 = Integer.MAX_VALUE;
            int mn2 = Integer.MAX_VALUE;
            for (int x : units[i]) {
                if (x < mn1) { mn2 = mn1; mn1 = x; }
                else if (x < mn2) { mn2 = x; }
            }
            a[i] = mn1;
            total += mn1;
            g[i] = units[i].length >= 2 ? (long) mn2 - mn1 : -1;
        }
        HashMap<Long, Long> gainByA = new HashMap<>();
        for (int i = 0; i < m; i++) {
            if (g[i] > 0) gainByA.merge(a[i], g[i], Long::sum);
        }
        TreeSet<Long> distinctSet = new TreeSet<>();
        for (long v : a) distinctSet.add(v);
        ArrayList<Long> distinct = new ArrayList<>(distinctSet);
        HashMap<Long, Long> pref = new HashMap<>();
        long suffix = 0;
        HashMap<Long, Long> h = new HashMap<>();
        for (int i = distinct.size() - 1; i >= 0; i--) {
            long t = distinct.get(i);
            suffix += gainByA.getOrDefault(t, 0L);
            h.put(t, t + suffix);
        }
        long best = Long.MIN_VALUE / 4;
        for (long t : distinct) {
            best = Math.max(best, h.get(t));
            pref.put(t, best);
        }
        long ans = total;
        for (int i = 0; i < m; i++) {
            long cand = total - a[i] - (g[i] > 0 ? g[i] : 0) + pref.get(a[i]);
            ans = Math.max(ans, cand);
        }
        return ans;
    }
}
