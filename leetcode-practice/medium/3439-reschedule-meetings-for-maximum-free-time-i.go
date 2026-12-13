// LeetCode 3439. Reschedule Meetings for Maximum Free Time I — Medium
// https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-i/
// Submission 2207368657 — Accepted, Go

// My thinking: same idea as the Python version — the free time is
// split into gaps: before the first meeting, between consecutive
// meetings, and after the last one. The order of the meetings must stay
// the same, so rescheduling k adjacent meetings just slides them
// together and merges the k+1 gaps around them into a single free
// block. The answer is the largest sum of k+1 consecutive gaps, found
// with one sliding window over the gaps.
func maxFreeTime(eventTime int, k int, startTime []int, endTime []int) int {
    n := len(startTime)
    gaps := make([]int, n+1)
    gaps[0] = startTime[0]
    for i := 1; i < n; i++ {
        gaps[i] = startTime[i] - endTime[i-1]
    }
    gaps[n] = eventTime - endTime[n-1]
    window := 0
    for i := 0; i <= k; i++ {
        window += gaps[i]
    }
    best := window
    for i := k + 1; i <= n; i++ {
        window += gaps[i] - gaps[i-k-1]
        if window > best {
            best = window
        }
    }
    return best
}
