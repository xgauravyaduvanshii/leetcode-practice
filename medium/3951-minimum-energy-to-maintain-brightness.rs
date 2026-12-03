// LeetCode 3951. Minimum Energy to Maintain Brightness — Medium
// https://leetcode.com/problems/minimum-energy-to-maintain-brightness/
// Submission 2208920926 — Accepted, Rust (658/658 testcases)
//
// My thinking: same idea as the Python version — one bulb lights at
// most three positions (itself and its two neighbours), so reaching
// brightness needs at least ceil(brightness / 3) bulbs on at once,
// and that many always suffice: place them three apart and every
// position is lit. The same number of bulbs is needed at every
// active time unit, and bulbs can all be off when no interval is
// active, so the total energy is just that bulb count times the
// total active time. I merge the intervals (sorting by start and
// folding overlaps together) to get the total active time, then
// multiply.

impl Solution {
    pub fn min_energy(n: i32, brightness: i32, intervals: Vec<Vec<i32>>) -> i64 {
        let _ = n;
        let bulbs: i64 = (brightness as i64 + 2) / 3;

        let mut intervals = intervals;
        intervals.sort();
        let mut active: i64 = 0;
        let mut cur_start = intervals[0][0] as i64;
        let mut cur_end = intervals[0][1] as i64;
        for interval in intervals.iter().skip(1) {
            let start = interval[0] as i64;
            let end = interval[1] as i64;
            if start <= cur_end {
                cur_end = cur_end.max(end);
            } else {
                active += cur_end - cur_start + 1;
                cur_start = start;
                cur_end = end;
            }
        }
        active += cur_end - cur_start + 1;

        bulbs * active
    }
}
