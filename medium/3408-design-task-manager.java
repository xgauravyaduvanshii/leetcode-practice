// LeetCode 3408. Design Task Manager — Medium
// https://leetcode.com/problems/design-task-manager/
// Submission 2207310323 — Accepted, Java

// My thinking: execTop always wants the highest priority, breaking ties
// by the highest taskId, so a heap ordered by priority then taskId,
// both descending, hands it over at once. Edits and removals cannot
// reach into the heap cheaply, so I leave the old entries in place and
// remember the truth in a map from taskId to [userId, priority]: an edit
// just offers a fresh heap entry, a removal just deletes the map entry,
// and execTop polls and discards stale heap entries — ones whose task is
// gone or whose priority no longer matches the map — until the top entry
// is live. Every operation is then a heap offer or poll, O(log n).
import java.util.*;

class TaskManager {
    private Map<Integer, int[]> info;
    private PriorityQueue<int[]> heap;

    public TaskManager(List<List<Integer>> tasks) {
        info = new HashMap<>();
        heap = new PriorityQueue<>((a, b) -> a[0] != b[0]
                ? Integer.compare(b[0], a[0])
                : Integer.compare(b[1], a[1]));
        for (List<Integer> t : tasks) add(t.get(0), t.get(1), t.get(2));
    }

    public void add(int userId, int taskId, int priority) {
        info.put(taskId, new int[]{userId, priority});
        heap.offer(new int[]{priority, taskId});
    }

    public void edit(int taskId, int newPriority) {
        int userId = info.get(taskId)[0];
        info.put(taskId, new int[]{userId, newPriority});
        heap.offer(new int[]{newPriority, taskId});
    }

    public void rmv(int taskId) {
        info.remove(taskId);
    }

    public int execTop() {
        while (!heap.isEmpty()) {
            int[] top = heap.peek();
            int[] cur = info.get(top[1]);
            if (cur != null && cur[1] == top[0]) {
                heap.poll();
                info.remove(top[1]);
                return cur[0];
            }
            heap.poll();
        }
        return -1;
    }
}

/**
 * Your TaskManager object will be instantiated and called as such:
 * TaskManager obj = new TaskManager(tasks);
 * obj.add(userId,taskId,priority);
 * obj.edit(taskId,newPriority);
 * obj.rmv(taskId);
 * int param_4 = obj.execTop();
 */
