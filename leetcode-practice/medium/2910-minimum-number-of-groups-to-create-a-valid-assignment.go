// LeetCode 2910. Minimum Number of Groups to Create a Valid Assignment — Medium
// https://leetcode.com/problems/minimum-number-of-groups-to-create-a-valid-assignment/
// Submission 2206009353 — Accepted, Go
//
// My thinking: same idea as the Python version — every group has
// size x or x + 1 for one shared x, tried from 1 up to the smallest
// frequency. A value appearing f times needs a groups, or a + 1
// when the leftover can be spread over those groups; otherwise
// that x is impossible. Keep the smallest working total.
func minGroupsForValidAssignment(balls []int) int {
    freq := make(map[int]int)
    for _, x := range balls {
        freq[x]++
    }
    freqs := make([]int, 0, len(freq))
    minF := 1 << 60
    for _, f := range freq {
        freqs = append(freqs, f)
        if f < minF {
            minF = f
        }
    }
    ans := 1 << 60
    for x := 1; x <= minF; x++ {
        total := 0
        ok := true
        for _, f := range freqs {
            a := f / (x + 1)
            b := f % (x + 1)
            if b == 0 {
                total += a
            } else if x-b <= a {
                total += a + 1
            } else {
                ok = false
                break
            }
        }
        if ok && total < ans {
            ans = total
        }
    }
    return ans
}
