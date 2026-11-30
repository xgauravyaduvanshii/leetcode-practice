// LeetCode 3092. Most Frequent IDs — Medium
// https://leetcode.com/problems/most-frequent-ids/
// Submission 2206583607 — Accepted, Go
//
// My thinking: same idea as the Python version, tracked with plain
// maps instead of a heap — cnt holds each id's current frequency
// and freqCnt counts how many ids sit at each frequency, so the
// running maximum can be adjusted up on an increase and walked
// down while no id holds it. The answer after each step is that
// maximum (0 when every count has dropped back to zero).

func mostFrequentIDs(nums []int, freq []int) []int64 {
    cnt := make(map[int]int)
    freqCnt := make(map[int]int)
    maxFreq := 0
    ans := make([]int64, 0, len(nums))
    for i, num := range nums {
        old := cnt[num]
        if old > 0 {
            freqCnt[old]--
        }
        newCnt := old + freq[i]
        cnt[num] = newCnt
        if newCnt > 0 {
            freqCnt[newCnt]++
        }
        if newCnt > maxFreq {
            maxFreq = newCnt
        }
        for maxFreq > 0 && freqCnt[maxFreq] == 0 {
            maxFreq--
        }
        ans = append(ans, int64(maxFreq))
    }
    return ans
}
