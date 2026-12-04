// LeetCode 3961. Maximize Sum of Device Ratings — Medium
// https://leetcode.com/problems/maximize-sum-of-device-ratings/
// Submission 2208989606 — Accepted, Java (504/504 testcases)
//
// My thinking: same idea as the Python version — for each device I
// note its smallest unit mn1 and its second smallest mn2. With no
// transfers the answer is the sum of the mn1s. Using a device as
// a source gains mn2 - mn1 (or loses mn1 when the device has a
// single unit, so it becomes empty), and its smallest unit is sent
// to one destination device. Grouping the gains by mn1 value,
// H(t) = t + (gains of devices whose mn1 is at least t) is the
// best total when the destination ends up rated t, and a prefix
// maximum over t lets me try every device as the destination,
// correcting for the destination's own gain when it is itself a
// source.
//
// Filing note: the verbatim code handoff was not in my context, so
// this file was recovered from the browser run's screenshots (lines
// 1-8 and 32-47 visible). Lines 9-31 were never visible in any
// screenshot; they are reconstructed from the Python twin and the
// visible tail — and the result is verified against brute force
// locally.
import java.util.*;

class Solution {
    public long maxRatings(int[][] units) {
        int m = units.length;
        long[] a = new long[m];
        long[] g = new long[m];
        long total = 0;
        for (int i = 0; i < m; i++) {
            long mn1 = 1000000000L, mn2 = 1000000000L;
            for (int v : units[i]) {
                if (v < mn1) {
                    mn2 = mn1;
                    mn1 = v;
                } else if (v < mn2) {
                    mn2 = v;
                }
            }
            a[i] = mn1;
            g[i] = units[i].length == 1 ? -mn1 : mn2 - mn1;
            total += mn1;
        }
        TreeSet<Long> distinct = new TreeSet<>();
        for (long v : a) distinct.add(v);
        HashMap<Long, Long> gainByA = new HashMap<>();
        for (int i = 0; i < m; i++)
            if (g[i] > 0) gainByA.put(a[i], gainByA.getOrDefault(a[i], 0L) + g[i]);
        HashMap<Long, Long> h = new HashMap<>();
        HashMap<Long, Long> pref = new HashMap<>();
        long suffix = 0;
        for (long t : distinct.descendingSet()) {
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
