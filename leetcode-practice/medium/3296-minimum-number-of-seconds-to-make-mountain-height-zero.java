// 3296. Minimum Number of Seconds to Make Mountain Height Zero (Medium)
// https://leetcode.com/problems/minimum-number-of-seconds-to-make-mountain-height-zero/
// Submission 2207079170 -- Accepted, Java

class Solution {
    public long minNumberOfSeconds(int mountainHeight, int[] workerTimes) {
        // My thinking:
        // Same as the Python version: the height a worker can reduce in T
        // seconds grows with T, so I binary-search the smallest feasible T.
        // For a worker with base time t, x units cost t*x*(x+1)/2 seconds,
        // which inverts to x = floor((sqrt(1 + 8*T/t) - 1) / 2); I sum x
        // over all workers and check whether it reaches the height.
        long lo = 0;
        long hi = (long) mountainHeight * (mountainHeight + 1) / 2 * min(workerTimes);
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (can(mid, mountainHeight, workerTimes)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean can(long t, int mountainHeight, int[] workerTimes) {
        long total = 0;
        for (int w : workerTimes) {
            long x = ((long) Math.sqrt(1 + 8.0 * t / w) - 1) / 2;
            total += x;
            if (total >= mountainHeight) return true;
        }
        return total >= mountainHeight;
    }

    private int min(int[] a) {
        int m = a[0];
        for (int v : a) m = Math.min(m, v);
        return m;
    }
}
