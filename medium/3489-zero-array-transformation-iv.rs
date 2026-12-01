// LeetCode 3489. Zero Array Transformation IV — Medium
// https://leetcode.com/problems/zero-array-transformation-iv/
// Submission 2207467723 — Accepted, Rust

// My thinking: same idea as the Python version — binary search the
// smallest k whose first k queries can zero the array. For one index,
// the queries covering it each contribute their val at most once for
// that index, and using a query for one index never blocks using it
// for another, because each query lets me pick any subset of its
// range. So each index is an independent subset-sum question: can
// some of its covering vals add up to exactly nums[i]? A boolean DP
// array answers it (vals are at most 10, nums[i] at most 1000, so the
// table stays tiny). If even all the queries cannot zero every index,
// the answer is -1; if nums is already all zero, k = 0 works.
impl Solution {
    pub fn min_zero_array(nums: Vec<i32>, queries: Vec<Vec<i32>>) -> i32 {
        let n = nums.len();
        // covering[i] = [(query index, val), ...] for every query whose
        // range includes i, in query order.
        let mut covering: Vec<Vec<(usize, i32)>> = vec![Vec::new(); n];
        for (j, q) in queries.iter().enumerate() {
            let (l, r, v) = (q[0] as usize, q[1] as usize, q[2]);
            for i in l..=r {
                covering[i].push((j, v));
            }
        }

        let feasible = |k: usize| -> bool {
            for i in 0..n {
                let target = nums[i] as usize;
                if target == 0 {
                    continue;
                }
                // reach[b] <=> some subset of the covering vals seen
                // so far sums to b. Start with only sum 0.
                let mut reach = vec![false; target + 1];
                reach[0] = true;
                for &(j, v) in &covering[i] {
                    if j >= k {
                        break;
                    }
                    let v = v as usize;
                    if v > target {
                        continue;
                    }
                    for s in (0..=target - v).rev() {
                        if reach[s] {
                            reach[s + v] = true;
                        }
                    }
                }
                if !reach[target] {
                    return false;
                }
            }
            true
        };

        if !feasible(queries.len()) {
            return -1;
        }
        let mut lo = 0usize;
        let mut hi = queries.len();
        while lo < hi {
            let mid = (lo + hi) / 2;
            if feasible(mid) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        lo as i32
    }
}
