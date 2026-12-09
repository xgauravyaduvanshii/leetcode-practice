// LeetCode 202. Happy Number — Easy
// https://leetcode.com/problems/happy-number/
// Submission 2213113424 — Accepted, Rust

// My thinking: I keep replacing the number with the
// sum of the squares of its digits. If I ever reach
// 1, it is happy. If I see a number I have already
// seen, I am going in a loop and it will never
// reach 1 — so I remember every number I visit.
impl Solution {
    pub fn is_happy(mut n: i32) -> bool {
        let mut seen = std::collections::HashSet::new();
        while n != 1 && !seen.contains(&n) {
            seen.insert(n);
            let mut sum = 0;
            let mut m = n;
            while m > 0 {
                let d = m % 10;
                sum += d * d;
                m /= 10;
            }
            n = sum;
        }
        n == 1
    }
}
