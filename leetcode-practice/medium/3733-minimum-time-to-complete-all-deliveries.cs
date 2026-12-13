// LeetCode 3733. Minimum Time to Complete All Deliveries — Medium
// https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/
// Submission 2208214508 — Accepted, C# (1026/1026)
//
// My thinking: same idea as the Python version — the answer
// is monotone in T, so I binary-search the smallest T in
// [0, 4 * 10^9]. For a given T, drone i has c_i =
// T - T / r_i usable hours. The hours both drones can use
// are the shared hours: T - T / r1 - T / r2 + T / lcm,
// with lcm from gcd(r1, r2). Drone 1's exclusive hours are
// T / r2 - T / lcm and drone 2's are T / r1 - T / lcm. T is
// feasible when d1 <= c1 and d2 <= c2 and the deliveries
// that cannot fit in the exclusive hours, max(0, d1 -
// exclusive1) + max(0, d2 - exclusive2), fit in the shared
// hours. All arithmetic is long. O(log 4 * 10^9) time,
// O(1) extra space.
public class Solution {
    public long MinimumTime(int[] d, int[] r) {
        long d1 = d[0], d2 = d[1];
        long r1 = r[0], r2 = r[1];
        long lcm = r1 / Gcd(r1, r2) * r2;

        long lo = 0, hi = 4000000000;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (Feasible(mid, d1, d2, r1, r2, lcm)) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }

    private bool Feasible(long t, long d1, long d2, long r1, long r2, long lcm) {
        long c1 = t - t / r1;
        long c2 = t - t / r2;
        if (d1 > c1 || d2 > c2) {
            return false;
        }
        long shared = t - t / r1 - t / r2 + t / lcm;
        long exclusive1 = t / r2 - t / lcm;
        long exclusive2 = t / r1 - t / lcm;
        return Math.Max(0, d1 - exclusive1) + Math.Max(0, d2 - exclusive2) <= shared;
    }

    private long Gcd(long a, long b) {
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return a;
    }
}
