// LeetCode 3814. Maximum Capacity Within Budget — Medium
// https://leetcode.com/problems/maximum-capacity-within-budget/
// Submission 2208572977 — Accepted, Go (1023/1023)
//
// My thinking: at most two machines, and their total cost must stay
// strictly under the budget. I sort the machines by cost and keep a
// prefix array of the best capacity seen so far. For each machine taken
// as the second (more expensive) one, I binary-search the cheapest
// prefix of machines whose cost is small enough to pair with it, and
// combine its capacity with the best prefix capacity. A single machine
// on its own is also a candidate. Sorting plus the binary search makes
// the whole thing O(n log n).
import "sort"

func maxCapacity(costs []int, capacity []int, budget int) int {
    type pair struct{ cost, cap int }
    n := len(costs)
    pairs := make([]pair, n)
    for i := 0; i < n; i++ {
        pairs[i] = pair{costs[i], capacity[i]}
    }
    sort.Slice(pairs, func(i, j int) bool { return pairs[i].cost < pairs[j].cost })
    pref := make([]int, n)
    for i := 0; i < n; i++ {
        if i == 0 {
            pref[i] = pairs[i].cap
        } else if pairs[i].cap > pref[i-1] {
            pref[i] = pairs[i].cap
        } else {
            pref[i] = pref[i-1]
        }
    }
    ans := 0
    for i := 0; i < n; i++ {
        c, cap := pairs[i].cost, pairs[i].cap
        if c < budget && cap > ans {
            ans = cap
        }
        limit := budget - c
        lo, hi, j := 0, i-1, -1
        for lo <= hi {
            mid := (lo + hi) / 2
            if pairs[mid].cost < limit {
                j = mid
                lo = mid + 1
            } else {
                hi = mid - 1
            }
        }
        if j >= 0 && cap+pref[j] > ans {
            ans = cap + pref[j]
        }
    }
    return ans
}
