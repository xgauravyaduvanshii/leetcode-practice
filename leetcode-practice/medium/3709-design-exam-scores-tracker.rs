// LeetCode 3709. Design Exam Scores Tracker — Medium
// https://leetcode.com/problems/design-exam-scores-tracker/
// Submission 2208191888 — Accepted, Rust (771/771)
//
// My thinking: same idea as the Python version — records
// arrive in strictly increasing time order, so I keep two
// parallel arrays: the record times and a prefix sum with
// prefix[0] = 0, where prefix[i] is the total score of the
// first i records. Recording an exam just appends its time
// and the running total. For a query [start_time, end_time]
// I binary-search the first time that is at least
// start_time (partition_point over t < start_time) and the
// count of times at most end_time (partition_point over
// t <= end_time); if that range is empty the answer is 0,
// otherwise it is prefix[right] - prefix[left], the sum of
// exactly the records inside the interval. Scores can reach
// 10^9 each over 10^5 records, so the prefix sums are i64.
// O(log n) per query, O(n) extra space.
struct ExamTracker {
    times: Vec<i32>,
    prefix: Vec<i64>,
}


/**
 * `&self` means the method takes an immutable reference.
 * If you need a mutable reference, change it to `&mut self` instead.
 */
impl ExamTracker {

    fn new() -> Self {
        Self {
            times: Vec::new(),
            prefix: vec![0],
        }
    }

    fn record(&mut self, time: i32, score: i32) {
        self.times.push(time);
        let total = self.prefix.last().unwrap() + score as i64;
        self.prefix.push(total);
    }

    fn total_score(&self, start_time: i32, end_time: i32) -> i64 {
        let left = self.times.partition_point(|&t| t < start_time);
        let right = self.times.partition_point(|&t| t <= end_time);
        if left >= right {
            return 0;
        }
        self.prefix[right] - self.prefix[left]
    }
}

// Your ExamTracker object will be instantiated and called as such:
// let obj = ExamTracker::new();
// obj.record(time, score);
// let ret_2: i64 = obj.total_score(startTime, endTime);
