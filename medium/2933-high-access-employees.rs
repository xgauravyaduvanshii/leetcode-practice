// LeetCode 2933. High-Access Employees — Medium
// https://leetcode.com/problems/high-access-employees/
// Submission 2206039419 — Accepted, Rust
//
// My thinking: same idea as the Python version — turn each time
// into minutes, sort each employee's times, and check every window
// of three consecutive accesses for a span strictly under 60
// minutes.
impl Solution {
    pub fn find_high_access_employees(access_times: Vec<Vec<String>>) -> Vec<String> {
        use std::collections::HashMap;
        let mut times: HashMap<String, Vec<i32>> = HashMap::new();
        for entry in access_times {
            let name = entry[0].clone();
            let t = &entry[1];
            let minutes = t[0..2].parse::<i32>().unwrap() * 60 + t[2..4].parse::<i32>().unwrap();
            times.entry(name).or_default().push(minutes);
        }
        let mut ans = Vec::new();
        for (name, mut ts) in times {
            ts.sort();
            for i in 0..ts.len().saturating_sub(2) {
                if ts[i + 2] - ts[i] < 60 {
                    ans.push(name.clone());
                    break;
                }
            }
        }
        ans
    }
}
