// LeetCode 4079. Prime Subset Selection I — Medium
// https://leetcode.com/problems/prime-subset-selection-i/
// Submission 2209453210 — Accepted, Rust
//
// My thinking: same idea as the Python version — to select as many
// primes as possible under a sum cap, take the smallest primes first
// (any k primes cost at least as much as the k smallest, so the
// greedy choice never hurts). I sieve the primes up to n, then walk
// them in increasing order, adding each one while the running sum
// stays <= s.
impl Solution {
    pub fn max_primes(n: i32, s: i32) -> Vec<i32> {
        if n < 2 {
            return vec![];
        }
        let n = n as usize;
        let mut is_prime = vec![true; n + 1];
        is_prime[0] = false;
        is_prime[1] = false;
        let mut i = 2usize;
        while i * i <= n {
            if is_prime[i] {
                let mut j = i * i;
                while j <= n {
                    is_prime[j] = false;
                    j += i;
                }
            }
            i += 1;
        }
        let mut res: Vec<i32> = Vec::new();
        let mut total = 0i32;
        for p in 2..=n {
            if is_prime[p] {
                let p = p as i32;
                if total + p > s {
                    break;
                }
                total += p;
                res.push(p);
            }
        }
        res
    }
}
