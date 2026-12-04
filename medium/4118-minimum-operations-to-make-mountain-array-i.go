// LeetCode 4118. Minimum Operations to Make Mountain Array I — Medium
// https://leetcode.com/problems/minimum-operations-to-make-mountain-array-i/
// Submission 2209515652 — Accepted, Go
//
// My thinking: same idea as the Python version — for each position i
// and each possible value v, left[i][v] is the cheapest cost to make
// the prefix up to i strictly increasing and ending at v, and
// right[i][v] (built right-to-left into nxt) is the cheapest cost to
// make the suffix from i strictly decreasing starting at v; both use
// a running minimum over smaller values. A peak at i with value v
// then costs left[i][v] + right[i][v] - |nums[i] - v| (the peak's
// own cost counted twice), and I take the minimum over interior
// peaks and values. Values up to max(nums) + n always leave room for
// a peak, and n < 3 is impossible.
func minOperations(nums []int) int {
    n := len(nums)
    if n < 3 {
        return -1
    }
    maxV := 0
    for _, x := range nums {
        if x > maxV {
            maxV = x
        }
    }
    V := maxV + n
    const INF = 1 << 60
    left := make([][]int, n)
    prev := make([]int, V+1)
    for i := range prev {
        prev[i] = INF
    }
    for i, val := range nums {
        cur := make([]int, V+1)
        for v := range cur {
            cur[v] = INF
        }
        if i == 0 {
            for v := 1; v <= V; v++ {
                cur[v] = absInt(val - v)
            }
        } else {
            best := INF
            for v := 1; v <= V; v++ {
                if prev[v-1] < best {
                    best = prev[v-1]
                }
                if best < INF {
                    cur[v] = best + absInt(val-v)
                }
            }
        }
        left[i] = cur
        prev = cur
    }
    ans := INF
    nxt := make([]int, V+1)
    for i := range nxt {
        nxt[i] = INF
    }
    for i := n - 1; i >= 0; i-- {
        val := nums[i]
        cur := make([]int, V+1)
        for v := range cur {
            cur[v] = INF
        }
        if i == n-1 {
            for v := 1; v <= V; v++ {
                cur[v] = absInt(val - v)
            }
        } else {
            best := INF
            for v := 1; v <= V; v++ {
                if nxt[v-1] < best {
                    best = nxt[v-1]
                }
                if best < INF {
                    cur[v] = best + absInt(val-v)
                }
            }
        }
        if i > 0 && i < n-1 {
            li := left[i]
            for v := 1; v <= V; v++ {
                if li[v] < INF && cur[v] < INF {
                    total := li[v] + cur[v] - absInt(val-v)
                    if total < ans {
                        ans = total
                    }
                }
            }
        }
        nxt = cur
    }
    if ans >= INF {
        return -1
    }
    return ans
}

func absInt(x int) int {
    if x < 0 {
        return -x
    }
    return x
}
