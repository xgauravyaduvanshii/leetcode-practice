// LeetCode 3765. Complete Prime Number — Medium
// https://leetcode.com/problems/complete-prime-number/
// Submission 2208422890 — Accepted, Rust (1857/1857)
//
// My thinking: a number is complete prime only when every prefix
// and every suffix is prime, so I just test each prefix and each
// suffix in turn and stop at the first one that is not prime. The
// primality test is plain trial division up to the square root,
// skipping even divisors after checking 2 — plenty fast since
// num has at most 10 digits.
impl Solution {
    pub fn complete_prime(num: i32) -> bool {
        let s = num.to_string();
        let bytes = s.as_bytes();
        for k in 1..=bytes.len() {
            let prefix: i32 = s[..k].parse().unwrap();
            if !Self::is_prime(prefix) {
                return false;
            }
            let suffix: i32 = s[bytes.len() - k..].parse().unwrap();
            if !Self::is_prime(suffix) {
                return false;
            }
        }
        true
    }

    fn is_prime(n: i32) -> bool {
        if n < 2 {
            return false;
        }
        if n % 2 == 0 {
            return n == 2;
        }
        let mut d = 3;
        while d * d <= n {
            if n % d == 0 {
                return false;
            }
            d += 2;
        }
        true
    }
}
