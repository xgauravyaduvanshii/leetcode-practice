// LeetCode 3829. Design Ride Sharing System — Medium
// https://leetcode.com/problems/design-ride-sharing-system/
// Submission 2208590178 — Accepted, Go (844/844)
//
// My thinking: riders and drivers both match in arrival order, so
// each side is a FIFO queue. Cancelling a rider must not disturb the
// queue order, so instead of removing from the middle of the queue I
// keep a map of riders still waiting; MatchDriverWithRider lazily
// drops queue heads that are no longer waiting, then pairs the
// earliest waiting rider with the earliest driver. A cancel of an
// already-matched (or never-added) rider is a no-op because the
// waiting map simply does not contain it.
type RideSharingSystem struct {
    riders  []int
    drivers []int
    waiting map[int]bool
}

func Constructor() RideSharingSystem {
    return RideSharingSystem{waiting: make(map[int]bool)}
}

func (this *RideSharingSystem) AddRider(riderId int) {
    this.riders = append(this.riders, riderId)
    this.waiting[riderId] = true
}

func (this *RideSharingSystem) AddDriver(driverId int) {
    this.drivers = append(this.drivers, driverId)
}

func (this *RideSharingSystem) MatchDriverWithRider() []int {
    for len(this.riders) > 0 && !this.waiting[this.riders[0]] {
        this.riders = this.riders[1:]
    }
    if len(this.riders) == 0 || len(this.drivers) == 0 {
        return []int{-1, -1}
    }
    rider := this.riders[0]
    this.riders = this.riders[1:]
    delete(this.waiting, rider)
    driver := this.drivers[0]
    this.drivers = this.drivers[1:]
    return []int{driver, rider}
}

func (this *RideSharingSystem) CancelRider(riderId int) {
    delete(this.waiting, riderId)
}
