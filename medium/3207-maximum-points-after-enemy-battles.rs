// LeetCode 3207. Maximum Points After Enemy Battles — Medium
// https://leetcode.com/problems/maximum-points-after-enemy-battles/
// Submission 2206766490 — Accepted, Rust
//
// My thinking: same idea as the Python version — collect the
// energy of every enemy except the weakest by marking them
// defeated, then battle the weakest repeatedly; the points are
// the total energy divided by the weakest energy. i64 guards
// the sums.

impl Solution {
    pub fn maximum_points(mut enemy_energies: Vec<i32>, current_energy: i32) -> i64 {
        enemy_energies.sort();
        let smallest = enemy_energies[0] as i64;
        if (current_energy as i64) < smallest {
            return 0;
        }
        let total: i64 = current_energy as i64 + enemy_energies[1..].iter().map(|&x| x as i64).sum::<i64>();
        total / smallest
    }
}
