// LeetCode 2831. Find the Longest Equal Subarray — Medium
// https://leetcode.com/problems/find-the-longest-equal-subarray/
// Submission 2205341647 — Accepted, Go
//
// My thinking: same idea as the Python version — group the
// positions of each value, then slide a window over each
// position list; the deletions a window needs are its span
// minus its size, and the window shrinks while that exceeds k.
func longestEqualSubarray(nums []int, k int) int {
    pos := make(map[int][]int)
    for i, v := range nums {
        pos[v] = append(pos[v], i)
    }
    ans := 0
    for _, p := range pos {
        left := 0
        for right := range p {
            for (p[right]-p[left]+1)-(right-left+1) > k {
                left++
            }
            if right-left+1 > ans {
                ans = right - left + 1
            }
        }
    }
    return ans
}
