// LeetCode 3440. Reschedule Meetings for Maximum Free Time II — Medium
// https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-ii/
// Submission 2207375392 — Accepted, Rust

// My thinking: same idea as the Python version — the free time is split
// into gaps: before the first meeting, between consecutive meetings, and
// after the last one. Take one meeting out and its two neighbouring gaps
// join up. If the meeting can be parked in some other gap big enough to
// hold it, the freed block is the left gap + the meeting's own duration
// + the right gap. If no other gap fits it, the meeting can still slide
// within its own merged interval, pushed to one end, which frees just
// the left gap + the right gap. The trap is thinking the slide needs a
// neighbouring gap at least as large as the meeting — it does not,
// because sliding never moves the meeting out of its interval. I keep
// the three largest gaps, which is enough to find the biggest
// non-neighbouring gap for every meeting (at most two gaps are
// neighbours of any one meeting), and take the best freed block over
// all meetings.
impl Solution {
    pub fn max_free_time(event_time: i32, start_time: Vec<i32>, end_time: Vec<i32>) -> i32 {
        let n = start_time.len();
        let mut gaps = vec![0; n + 1];
        gaps[0] = start_time[0];
        for i in 1..n {
            gaps[i] = start_time[i] - end_time[i - 1];
        }
        gaps[n] = event_time - end_time[n - 1];
        // Indices of the three largest gaps, biggest first.
        let mut top: Vec<usize> = (0..=n).collect();
        top.sort_by_key(|&j| std::cmp::Reverse(gaps[j]));
        top.truncate(3);
        let mut best = 0;
        for i in 0..n {
            let d = end_time[i] - start_time[i];
            let mut host: Option<i32> = None;
            for &j in &top {
                if j != i && j != i + 1 {
                    host = Some(gaps[j]);
                    break;
                }
            }
            let cand = match host {
                Some(h) if h >= d => gaps[i] + d + gaps[i + 1],
                _ => gaps[i] + gaps[i + 1],
            };
            best = best.max(cand);
        }
        best
    }
}
