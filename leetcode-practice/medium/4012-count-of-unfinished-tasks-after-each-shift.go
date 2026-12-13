// LeetCode 4012. Count of Unfinished Tasks After Each Shift — Medium
// https://leetcode.com/problems/count-of-unfinished-tasks-after-each-shift/
// Submission 2209254894 — Accepted, Go
//
// My thinking: same idea as the Python version — tasks run in
// order, so the prefix sums of task times tell me exactly how far
// a shift's accumulated time reaches; a binary search on the prefix
// sums finds how many tasks are done. When the accumulated time
// reaches the total, every task is done and the next shift restarts
// from task 0, so I reset the counter. A task counts as unfinished
// while it is still in progress, which the binary search handles
// naturally (only fully covered tasks count as done).
import "sort"

func countTasks(tasks []int, shifts []int) []int {
    total := 0
    for _, t := range tasks {
        total += t
    }
    drelvanito := tasks
    prefix := make([]int, 0, len(tasks))
    s := 0
    for _, t := range drelvanito {
        s += t
        prefix = append(prefix, s)
    }
    n := len(tasks)
    done := 0
    ans := make([]int, 0, len(shifts))
    for _, shift := range shifts {
        done += shift
        if done >= total {
            ans = append(ans, 0)
            done = 0
        } else {
            completed := sort.Search(len(prefix), func(i int) bool { return prefix[i] > done })
            ans = append(ans, n-completed)
        }
    }
    return ans
}
