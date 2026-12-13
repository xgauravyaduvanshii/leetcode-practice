// LeetCode 3885. Design Event Manager — Medium
// https://leetcode.com/problems/design-event-manager/
// Submission 2208867011 — Accepted, Go (788/788)
//
// My thinking: same idea as the Python version — each event's
// live priority lives in a map and every (priority, eventId)
// pair is pushed into a max-heap ordered by highest priority
// first, smallest id on a tie. An update only changes the map
// and pushes a fresh entry; the old entry stays in the heap
// but goes stale. Polling pops heap tops until one is found
// whose priority still matches the map, which is the true
// highest-priority live event, and removing it from the map
// deactivates it. Each operation costs O(log n) amortised.
import "container/heap"

type eventEntry struct {
    priority int
    id       int
}

type eventHeap []eventEntry

func (h eventHeap) Len() int { return len(h) }

func (h eventHeap) Less(i, j int) bool {
    if h[i].priority != h[j].priority {
        return h[i].priority > h[j].priority
    }
    return h[i].id < h[j].id
}

func (h eventHeap) Swap(i, j int) { h[i], h[j] = h[j], h[i] }

func (h *eventHeap) Push(x any) { *h = append(*h, x.(eventEntry)) }

func (h *eventHeap) Pop() any {
    old := *h
    n := len(old)
    x := old[n-1]
    *h = old[:n-1]
    return x
}

type EventManager struct {
    live map[int]int
    heap *eventHeap
}

func Constructor(events [][]int) EventManager {
    em := EventManager{live: make(map[int]int), heap: &eventHeap{}}
    heap.Init(em.heap)
    for _, e := range events {
        em.live[e[0]] = e[1]
        heap.Push(em.heap, eventEntry{priority: e[1], id: e[0]})
    }
    return em
}

func (this *EventManager) UpdatePriority(eventId int, newPriority int) {
    if _, ok := this.live[eventId]; !ok {
        return
    }
    this.live[eventId] = newPriority
    heap.Push(this.heap, eventEntry{priority: newPriority, id: eventId})
}

func (this *EventManager) PollHighest() int {
    for this.heap.Len() > 0 {
        top := (*this.heap)[0]
        if p, ok := this.live[top.id]; ok && p == top.priority {
            heap.Pop(this.heap)
            delete(this.live, top.id)
            return top.id
        }
        heap.Pop(this.heap)
    }
    return -1
}
