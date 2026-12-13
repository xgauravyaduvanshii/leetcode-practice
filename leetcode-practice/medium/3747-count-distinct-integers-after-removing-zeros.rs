// LeetCode 3747. Count Distinct Integers After Removing Zeros — Medium
// https://leetcode.com/problems/count-distinct-integers-after-removing-zeros/
// Submission 2208290976 — Accepted, Rust (1200/1200)
//
// My thinking: removing zeros can only shorten a
// number, so the distinct values written down are
// exactly the positive integers up to n with no zero
// digit: every such number is its own image, and any
// other image has its zeros stripped away to one of
// them. I count them by length: all shorter lengths
// contribute 9^l (first digit 1-9, the rest 1-9), then
// I walk n's digits from the left, adding (d - 1) *
// 9^(remaining) choices at each position where a smaller
// non-zero digit can go, stopping at the first zero,
// and adding 1 when n itself has no zero.
impl Solution {
    pub fn count_distinct(n: i64) -> i64 {
        let digits: Vec<i64> = n.to_string().bytes().map(|b| (b - b'0') as i64).collect();
        let len = digits.len();
        let mut total: i64 = 0;
        let mut pow9: i64 = 9;
        for _ in 1..len {
            total += pow9;
            pow9 *= 9;
        }
        let mut complete = true;
        for (i, &d) in digits.iter().enumerate() {
            if d == 0 {
                complete = false;
                break;
            }
            total += (d - 1) * 9i64.pow((len - 1 - i) as u32);
        }
        if complete {
            total += 1;
        }
        total
    }
}
