// LeetCode 3371. Identify the Largest Outlier in an Array — Medium
// https://leetcode.com/problems/identify-the-largest-outlier-in-an-array/
// Submission 2207256663 — Accepted, Go
//
// My thinking: call the total of the whole array S. If a value v is
// the outlier and some other value u is the sum element, then the
// special numbers add up to u, and together with v and u they make S
// — so u must equal (S - v) / 2. I count how many times each value
// appears, then try every value as the outlier: when S - v is even and
// the needed sum value u is present at a different index (if u equals
// v I need it to appear at least twice, once for the outlier and once
// for the sum element), v is a possible outlier, and I keep the
// largest one.
//
// NOTE: the first Go submission (2207255023) was Wrong Answer because
// it tracked the best outlier with a -1 sentinel: a negative outlier
// such as -517 is smaller than -1, so it was never recorded. This
// version uses a found flag instead, so negative outliers count.

func getLargestOutlier(nums []int) int {
    total := 0
    counts := make(map[int]int)
    for _, v := range nums {
        total += v
        counts[v]++
    }
    best := 0
    found := false
    for _, v := range nums {
        rem := total - v
        if rem%2 != 0 {
            continue
        }
        u := rem / 2
        // How many copies of u are left for the sum element once the
        // index of v is taken: one fewer if u happens to equal v.
        need := counts[u]
        if u == v {
            need--
        }
        if need > 0 && (!found || v > best) {
            best = v
            found = true
        }
    }
    return best
}
