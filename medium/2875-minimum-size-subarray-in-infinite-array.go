// LeetCode 2875. Minimum Size Subarray in Infinite Array — Medium
// https://leetcode.com/problems/minimum-size-subarray-in-infinite-array/
// Submission 2205968223 — Accepted, Go
//
// My thinking: same idea as the Python version — the numbers are
// all positive, so a shortest subarray either sits inside one copy
// (sliding window) or wraps around as suffix + whole copies +
// prefix, where the prefix sum I need is fixed modulo the copy
// total and looked up in a table of prefix sums.
func minSizeSubarray(nums []int, target int) int {
    n := len(nums)
    total := 0
    for _, x := range nums {
        total += x
    }
    const inf = 1 << 60
    ans := inf
    left := 0
    cur := 0
    for right, x := range nums {
        cur += x
        for cur > target && left <= right {
            cur -= nums[left]
            left++
        }
        if cur == target {
            if right-left+1 < ans {
                ans = right - left + 1
            }
        }
    }
    pref := map[int]int{0: 0}
    s := 0
    for j, x := range nums {
        s += x
        pref[s] = j + 1
    }
    suf := 0
    for i := n; i >= 0; i-- {
        ls := n - i
        r := (target - suf) % total
        if r < 0 {
            r += total
        }
        for _, p := range []int{r, r + total} {
            if lp, ok := pref[p]; ok {
                rem := target - suf - p
                if rem >= 0 && rem%total == 0 {
                    cand := ls + lp + (rem/total)*n
                    if cand < ans {
                        ans = cand
                    }
                }
            }
        }
        if i > 0 {
            suf += nums[i-1]
        }
    }
    if ans == inf {
        return -1
    }
    return ans
}
